#!/usr/bin/env node
// Сверка прогнозов мониторинга с наблюдениями станций → <dir>/stats.json (+ недельный отчёт <dir>/reports/ГГГГ-ММ-ДД.md).
// Записи запусков (runs/*.jsonl) только читаются. Станция — независимая «истина»: радар сам с собой не сверяется.
//
// Правила (одни для всех источников):
//  • Осадки «в ближайшие 60 мин» по станции, записанной в момент выдачи прогноза (станции не смешиваем):
//      ДА  — станция видит осадки (текущая погода) в [t, t+60], или осадки за час > 0 с концом часа в [t+30, t+75];
//      НЕТ — ни одного «да», и «сухо» отмечено: FMI (данные раз в 10 мин) ≥ 3 раза, Keskkonnaagentuur (раз в час) ≥ 1 раз в [t, t+75];
//      иначе — «нет данных», в оценку не входит (отсутствие измерения ≠ отсутствие осадков).
//  • Начало осадков: только если в момент выдачи у станции сухо; наблюдённое начало — первое «да» в (t, t+120].
//  • Конец осадков: только Open-Meteo (радары конец не прогнозируют); наблюдённый конец — первое «сухо» после t.
//  • Температура: прогноз Open-Meteo на час H против станции, измерившей ровно в H (±5 мин), заблаговременность 1/3/6/12/24 ч.
//  • AUTO = радар EE+FI, если он измеряет над городом; иначе модель (как на сайте). Тип осадков у AUTO — из модели.
"use strict";
const fs = require("fs"), path = require("path");
const { cell, summarize, HOR, MIN_N } = require("../weather/statistics/summary.js");
const SRC = ["om", "ee", "fi", "auto"];

function load(dir) {
  const rd = path.join(dir, "runs"), runs = [];
  if (!fs.existsSync(rd)) return runs;
  for (const f of fs.readdirSync(rd).filter(f => f.endsWith(".jsonl")).sort())
    for (const line of fs.readFileSync(path.join(rd, f), "utf8").split("\n")) { if (!line.trim()) continue; try { runs.push(JSON.parse(line)); } catch (e) {} }
  return runs.sort((a, b) => a.run - b.run);
}

// Наблюдения по городу: станция → время → запись (дубликаты из соседних запусков схлопываются)
function obsIndex(runs, city) {
  const P = new Map(), T = new Map();
  for (const r of runs) {
    const o = r.c[city] && r.c[city].obs; if (!o) continue;
    if (o.p) { if (!P.has(o.p.id)) P.set(o.p.id, new Map()); P.get(o.p.id).set(o.p.at, o.p); }
    if (o.t) { if (!T.has(o.t.id)) T.set(o.t.id, new Map()); T.get(o.t.id).set(o.t.at, o.t.v); }
  }
  const sorted = new Map([...P].map(([id, m]) => [id, [...m.values()].sort((a, b) => a.at - b.at)]));
  return { P: sorted, T };
}
// Осадки у станции в окне [a, a+60 мин]: "y" | "n" | null
function observed(list, a, fi) {
  if (!list) return null;
  let yes = false, no = 0;
  for (const x of list) {
    if (x.at >= a && x.at <= a + 3600 && x.s === "yes") yes = true;
    if (x.pr1h > 0 && x.prAt >= a + 1800 && x.prAt <= a + 4500) yes = true;
    if (x.at >= a && x.at <= a + 4500 && x.s === "recent" && x.at >= a + 1800) yes = true;
    if (x.at >= a && x.at <= a + 4500 && x.s === "no") no++;
  }
  if (yes) return "y";
  return no >= (fi ? 3 : 1) ? "n" : null;
}
// Наблюдённое начало — интервал (последнее «сухо», первое «да"]: у FMI ~10 мин, у Keskkonnaagentuur до часа
function onsetObs(list, a) {
  let prev = a;
  for (const x of list || []) {
    if (x.at <= a) continue;
    if (x.at > a + 7200) break;
    if (x.s === "yes") return { lo: prev, hi: x.at };
    if (x.s === "no") prev = x.at;
  }
  return null;
}
const endObs = (list, a) => { for (const x of list || []) if (x.at > a && x.at <= a + 3 * 3600 && x.s === "no") return x.at; return null; };
const stateAt = (list, a) => { let b = null; for (const x of list || []) if (Math.abs(x.at - a) <= (x.id && x.id.startsWith("fi:") ? 900 : 3900) && (!b || Math.abs(x.at - a) < Math.abs(b.at - a))) b = x; return b; };
const normKind = k => (k === "drizzle" ? "rain" : k === "hail" ? "rain" : k);

// прогноз источника на 60 мин: { y60, on, win:[lo,hi], end, kind } или null (источник не дал прогноза)
function fc(r, s) {
  const radar = x => (x && x.cov ? { y60: x.y60, on: x.on, win: x.wet ? [0, 0] : x.arr ? [x.arr.min, x.arr.max] : null } : null);
  if (s === "om") return r.om ? { y60: r.om.y60, on: r.om.on, win: r.om.on != null ? [r.om.on - 15, r.om.on + 15] : null, end: r.om.end, kind: r.om.kind } : null;
  if (s === "ee") return radar(r.ee);
  if (s === "fi") return radar(r.fi);
  const a = radar(r.auto);
  if (a) return Object.assign(a, { kind: r.om && r.om.kind, viaRadar: true });
  return fc(r, "om");
}


function compute(runs, nowS) {
  const days = new Map(), key = (d, c, s, v) => d + "|" + c + "|" + s + "|" + v;
  const get = (d, c, s, v) => { const k = key(d, c, s, v); if (!days.has(k)) days.set(k, Object.assign(cell(), { d, c, s, v })); return days.get(k); };
  const cities = new Set();
  runs.forEach(r => Object.keys(r.c).forEach(k => cities.add(k)));
  for (const city of cities) {
    const idx = obsIndex(runs, city);
    for (const r of runs) {
      const c = r.c[city]; if (!c) continue;
      const d = new Date(r.run * 1000).toISOString().slice(0, 10), mature = nowS - r.run >= 2 * 3600 + 900; // нужны наблюдения на 2 ч вперёд
      // доступность и свежесть источников (в момент запуска)
      const av = { om: r.src.om === "ok", ee: c.src && c.src.ee.st, fi: c.src && c.src.fi.st };
      for (const s of SRC) {
        const z = get(d, city, s, r.v);
        if (s === "om") { z.av++; if (av.om) z.avOk++; }
        else if (s === "auto") { z.av++; if (c.auto && c.auto.cov) z.avOk++; if (c.auto && c.auto.age != null) { z.age += c.auto.age; z.ageN++; } }
        else if (av[s] && av[s] !== "off") { z.av++; if (av[s] === "ok") z.avOk++; if (c.src[s].age != null) { z.age += c.src[s].age; z.ageN++; } }
      }
      const st = get(d, city, "obs", r.v);
      st.av++; if (c.obs && c.obs.t) { st.avOk++; st.age += (r.run - c.obs.t.at) / 60; st.ageN++; }
      if (!mature) continue;
      // температура (только модель; у радара температуры нет)
      if (c.om && c.obs && c.obs.t) {
        const tl = idx.T.get(c.obs.t.id), z = get(d, city, "om", r.v);
        c.om.th.forEach((fv, j) => {
          const vt = c.om.th0 + j * 3600, h = Math.round((vt - r.run) / 3600);
          if (!HOR.includes(h) || Math.abs((vt - r.run) / 3600 - h) > 0.5 || fv == null || !tl) return;
          let ov = null; for (const [at, v] of tl) if (Math.abs(at - vt) <= 300) ov = v;
          if (ov == null) return;
          const e = fv - ov;
          z.tn[h] = (z.tn[h] || 0) + 1; z.ta[h] = (z.ta[h] || 0) + Math.abs(e); z.ts[h] = (z.ts[h] || 0) + e * e; z.tb[h] = (z.tb[h] || 0) + e;
        });
      }
      // осадки
      const p = c.obs && c.obs.p; if (!p) continue;
      const list = idx.P.get(p.id), fiSt = p.id.startsWith("fi:"), ob = observed(list, r.run, fiSt);
      const now0 = stateAt(list, r.run), dryNow = now0 && now0.s === "no", wetNow = now0 && now0.s === "yes";
      for (const s of SRC) {
        const f = fc(c, s); if (!f) continue;
        const z = get(d, city, s, r.v);
        if (ob == null) { z.un++; continue; }
        if (f.y60 && ob === "y") z.h++; else if (!f.y60 && ob === "y") z.m++; else if (f.y60 && ob === "n") z.f++; else z.cn++;
        if (dryNow) {
          const o = onsetObs(list, r.run);
          if (o && f.on != null && f.on > 0) {
            const lo = (o.lo - r.run) / 60, hi = (o.hi - r.run) / 60;
            // ошибка — до ближайшей точки интервала наблюдения (внутри интервала — 0)
            const e = f.on < lo ? f.on - lo : f.on > hi ? f.on - hi : 0; z.on++; z.onA += Math.abs(e); z.onB += e;
            if (f.win && f.win[0] <= hi && f.win[1] >= lo) z.inW++;
          } else if (o && o.hi - r.run <= 3600) z.onMiss++;
        }
        if (s === "om" && wetNow && f.end != null) { const te = endObs(list, r.run); if (te != null) { const e = f.end - (te - r.run) / 60; z.en++; z.enA += Math.abs(e); z.enB += e; } }
        if (ob === "y" && f.kind && now0 && now0.kind && ["rain", "snow", "sleet", "drizzle", "freezing"].includes(now0.kind)) { z.ty++; if (normKind(f.kind) === normKind(now0.kind)) z.tyOk++; }
      }
    }
  }
  // компактная запись: округление сумм
  const round = o => { for (const k in o) { if (typeof o[k] === "number") o[k] = Math.round(o[k] * 100) / 100; else if (o[k] && typeof o[k] === "object") round(o[k]); } return o; };
  return [...days.values()].map(round);
}

function report(cells, from, to, cities) {
  const f = x => (x == null ? "—" : (Math.round(x * 100) / 100).toString()), pc = x => (x == null ? "—" : Math.round(x * 100) + "%");
  const inP = cells.filter(c => c.d >= from && c.d <= to);
  let md = "# Мониторинг точности " + from + " … " + to + "\n\nИстина — наблюдения метеостанций (Keskkonnaagentuur, FMI). «—» — данных недостаточно.\n\n";
  md += "| Город | Источник | t MAE/RMSE/bias, °C (n) | POD | FAR | CSI | осадки n (нет данных) | начало: ошибка, мин (n) / в окне | конец, мин | тип | доступность |\n|---|---|---|---|---|---|---|---|---|---|---|\n";
  for (const city of ["all", ...cities]) for (const s of [...SRC, "obs"]) {
    const S = summarize(inP.filter(c => (city === "all" || c.c === city) && c.s === s));
    if (!S.av.n) continue;
    md += "| " + city + " | " + s + " | " + (S.t.all.mae != null ? f(S.t.all.mae) + " / " + f(S.t.all.rmse) + " / " + f(S.t.all.bias) : "—") + " (" + S.t.all.n + ") | " +
      pc(S.p.pod) + " | " + pc(S.p.far) + " | " + pc(S.p.csi) + " | " + S.p.n + " (" + S.p.unk + ") | " + f(S.on.mae) + " (" + S.on.n + ") / " + pc(S.on.inWin) + " | " + f(S.end.mae) + " | " + pc(S.type.acc) + " | " + pc(S.av.ok) + " |\n";
  }
  return md;
}

function main() {
  const dir = process.argv[2] || "monitor-data", nowS = Math.round(Date.now() / 1000);
  const runs = load(dir);
  const cells = compute(runs, nowS);
  const cities = [...new Set(runs.flatMap(r => Object.keys(r.c)))];
  const meta = { gen: nowS, runs: runs.length, first: runs.length ? runs[0].run : null, last: runs.length ? runs[runs.length - 1].run : null,
    versions: [...new Set(runs.map(r => r.v))], cities, sources: [...SRC, "obs"], minN: MIN_N, hor: HOR };
  fs.writeFileSync(path.join(dir, "stats.json"), JSON.stringify({ meta, cells }));
  // недельный отчёт: раз в 7 дней от первого запуска
  if (runs.length && process.argv.includes("--report")) {
    const rdir = path.join(dir, "reports"); fs.mkdirSync(rdir, { recursive: true });
    const have = fs.readdirSync(rdir).filter(f => f.endsWith(".md")).sort(), last = have.length ? Date.parse(have[have.length - 1].slice(0, 10)) / 1000 : runs[0].run;
    if (nowS - last >= 7 * 86400) {
      const to = new Date(nowS * 1000).toISOString().slice(0, 10), from = new Date((nowS - 7 * 86400) * 1000).toISOString().slice(0, 10);
      fs.writeFileSync(path.join(rdir, to + ".md"), report(cells, from, to, cities));
      console.log("report", to);
    }
  }
  console.log("stats: runs", runs.length, "cells", cells.length);
}
if (require.main === module) main();
module.exports = { observed, compute, summarize, fc, report, obsIndex };
