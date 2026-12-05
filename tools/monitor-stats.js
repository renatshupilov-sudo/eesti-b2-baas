#!/usr/bin/env node
// Сверка прогнозов мониторинга с наблюдениями станций → <dir>/stats.json (+ недельный отчёт <dir>/reports/ГГГГ-ММ-ДД.md).
// Записи запусков (runs/*.jsonl) только читаются. Станция — независимая «истина»: радар сам с собой не сверяется.
//
// Правила (одни для всех источников):
//  • Осадки «в ближайшие 60 мин» по станции, записанной в момент выдачи прогноза (станции не смешиваем):
//      ДА — положительное наблюдение внутри окна или полностью вложенный положительный часовой итог;
//      НЕТ — сухие интервалы полностью покрывают окно; большие пробелы не интерполируются.
//      иначе — «нет данных», в оценку не входит (отсутствие измерения ≠ отсутствие осадков).
//  • Начало осадков: только если в момент выдачи у станции сухо; наблюдённое начало — первое «да» в (t, t+120].
//  • Конец осадков: только Open-Meteo; интервальная оценка, как и для начала.
//  • Температура: прогноз Open-Meteo на час H против станции, измерившей ровно в H (±5 мин), заблаговременность 1/3/6/12/24 ч.
//  • AUTO = радар EE+FI, если он измеряет над городом; иначе модель (как на сайте). Тип осадков у AUTO — из модели.
"use strict";
const fs = require("fs"), path = require("path");
const { cell, summarize, HOR, MIN_N } = require("../weather/statistics/summary.js");
const ALG = require("./algorithms.js");
// Формат stats.json и правила сверки. Статистика каждый раз пересчитывается из ВСЕХ сырых записей runs/*.jsonl,
// поэтому изменение правил (METHOD) применяется ко всей истории одинаково — периоды остаются сопоставимыми.
const SCHEMA = 2, METHOD = "m2", CADENCE_MIN = 15;
const SRC = ["om", "ee", "fi", "auto"];

function load(dir) {
  const rd = path.join(dir, "runs"), runs = [];
  if (!fs.existsSync(rd)) return runs;
  for (const f of fs.readdirSync(rd).filter(f => f.endsWith(".jsonl")).sort())
    for (const line of fs.readFileSync(path.join(rd, f), "utf8").split("\n")) {
      if (!line.trim()) continue;
      try { const r = JSON.parse(line); r.a = r.a || ALG.LEGACY; runs.push(r); } catch (e) {}
    }
  return runs.sort((a, b) => a.run - b.run);
}

// Наблюдения по городу: станция → время → запись (дубликаты из соседних запусков схлопываются)
function obsIndex(runs, city) {
  const P = new Map(), T = new Map();
  for (const r of runs) {
    const o = r.c[city] && r.c[city].obs; if (!o) continue;
    if (o.p) { if (!P.has(o.p.id)) P.set(o.p.id, new Map()); P.get(o.p.id).set(o.p.at, o.p); }
    if (o.t) { if (!T.has(o.t.id)) T.set(o.t.id, new Map()); T.get(o.t.id).set(o.t.at, o.t.v); }
    for (const h of o.history || []) {
      if (h.p) { if (!P.has(h.id)) P.set(h.id, new Map()); const m = P.get(h.id), old = m.get(h.p.at); m.set(h.p.at, {...old,...h.p, s: h.p.s === "unknown" && old ? old.s : h.p.s}); }
      if (h.t != null) { if (!T.has(h.id)) T.set(h.id, new Map()); T.get(h.id).set(h.at, h.t); }
    }
  }
  const sorted = new Map([...P].map(([id, m]) => [id, [...m.values()].sort((a, b) => a.at - b.at)]));
  return { P: sorted, T };
}
// Осадки у станции в окне [a, a+60 мин]: "y" | "n" | null
function observed(list, a, fi) {
  if (!list) return null;
  const b = a + 3600, gap = fi ? 1200 : 3900;
  // Positive point observations must be inside the target window.
  if (list.some(x => x.at >= a && x.at <= b && x.s === "yes")) return "y";
  // A positive hourly total proves rain only if its entire accumulation window is inside.
  if (list.some(x => x.pr1h > 0 && x.prAt - 3600 >= a && x.prAt <= b)) return "y";
  // Zero hourly totals cover their own accumulation interval; point observations
  // cover at most the nominal sampling cadence, never an arbitrarily long gap.
  const intervals = [];
  for (const x of list) {
    if (x.pr1h === 0 && Number.isFinite(x.prAt)) intervals.push([x.prAt - 3600, x.prAt]);
  }
  const dry = list.filter(x => x.s === "no" && x.by !== "pr1h");
  for (let i=1;i<dry.length;i++) {
    const l=dry[i-1].at, h=dry[i].at;
    if (h-l <= gap && !list.some(x => x.at>l && x.at<h && x.s !== "no" && x.s !== "unknown")) intervals.push([l,h]);
  }
  if (list.some(x=>x.s==="recent" && x.at>=a && x.at<=b && !(x.pr1h===0))) return null;
  let covered=a;
  for (const [l,h] of intervals.sort((x,y)=>x[0]-y[0])) {
    if (l>covered) break;
    if (h>covered) covered=h;
  }
  return covered>=b ? "n" : null;
}
function stateAt(list, a) {
  let best=null;
  for (const x of list || []) {
    const gap=x.id && x.id.startsWith("fi:") ? 1200 : 3900;
    if (x.at<=a && a-x.at<=gap && (!best || x.at>best.at)) best=x;
  }
  return best;
}
function transition(list, a, from, to, horizon) {
  const initial=stateAt(list,a);
  if (!initial || initial.s!==from || initial.by==="pr1h") return null;
  const gap=initial.id && initial.id.startsWith("fi:") ? 1200 : 3900;
  let prev=initial.at;
  for (const x of list || []) {
    if (x.at<=a) continue;
    if (x.at>a+horizon || x.at-prev>gap) return null;
    if (x.s===to && x.by!=="pr1h") return {lo:Math.max(a,prev),hi:x.at};
    if (x.s===from && x.by!=="pr1h") prev=x.at;
    else if (x.s!=="unknown") return null;
  }
  return null;
}
const onsetObs=(list,a)=>transition(list,a,"no","yes",7200);
const endObs=(list,a)=>transition(list,a,"yes","no",10800);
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
  // ячейка = день × город × источник × версия алгоритма (a); версия сайта (v) — для справки
  const days = new Map();
  const get = (d, c, s, r) => { const k = d + "|" + c + "|" + s + "|" + r.a; if (!days.has(k)) days.set(k, Object.assign(cell(), { d, c, s, a: r.a, v: r.v })); return days.get(k); };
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
        const z = get(d, city, s, r);
        if (s === "om") { z.av++; if (av.om) z.avOk++; }
        else if (s === "auto") { z.av++; if (c.auto && c.auto.cov) z.avOk++; if (c.auto && c.auto.age != null) { z.age += c.auto.age; z.ageN++; } }
        else if (av[s] && av[s] !== "off") { z.av++; if (av[s] === "ok") z.avOk++; if (c.src[s].age != null) { z.age += c.src[s].age; z.ageN++; } }
      }
      const st = get(d, city, "obs", r);
      st.av++; if (c.obs && c.obs.t) { st.avOk++; st.age += (r.run - c.obs.t.at) / 60; st.ageN++; }
      if (!mature) continue;
      // температура (только модель; у радара температуры нет)
      if (c.om && c.obs && c.obs.t) {
        const tl = idx.T.get(c.obs.t.id), z = get(d, city, "om", r);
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
        const z = get(d, city, s, r);
        if (ob == null) z.un++;
        else if (f.y60 && ob === "y") z.h++; else if (!f.y60 && ob === "y") z.m++; else if (f.y60 && ob === "n") z.f++; else z.cn++;
        if (dryNow) {
          const o = onsetObs(list, r.run);
          if (o && f.on != null && f.on > 0) {
            const lo = (o.lo - r.run) / 60, hi = (o.hi - r.run) / 60;
            // ошибка — до ближайшей точки интервала наблюдения (внутри интервала — 0)
            const e = f.on < lo ? f.on - lo : f.on > hi ? f.on - hi : 0; z.on++; z.onA += Math.abs(e); z.onB += e;
            if (f.win && f.win[0] <= hi && f.win[1] >= lo) z.inW++;
          } else if (o && o.hi - r.run <= 3600) z.onMiss++;
        }
        if (s === "om" && wetNow && f.end != null && nowS-r.run>=10800+900) { const te = endObs(list, r.run); if (te) { const lo=(te.lo-r.run)/60, hi=(te.hi-r.run)/60; const e=f.end<lo?f.end-lo:f.end>hi?f.end-hi:0; z.en++; z.enA += Math.abs(e); z.enB += e; } }
        if (ob === "y" && f.kind && now0 && now0.kind && ["rain", "snow", "sleet", "drizzle", "freezing"].includes(now0.kind)) { z.ty++; if (normKind(f.kind) === normKind(now0.kind)) z.tyOk++; }
      }
    }
  }
  // компактная запись: округление сумм
  const round = o => { for (const k in o) { if (typeof o[k] === "number") o[k] = Math.round(o[k] * 100) / 100; else if (o[k] && typeof o[k] === "object") round(o[k]); } return o; };
  return [...days.values()].map(round);
}

function report(cells, from, to, cities, cov) {
  const f = x => (x == null ? "—" : (Math.round(x * 100) / 100).toString()), pc = x => (x == null ? "—" : Math.round(x * 100) + "%");
  const inP = cells.filter(c => c.d >= from && c.d <= to);
  let md = "# Мониторинг точности " + from + " … " + to + "\n\nИстина — наблюдения метеостанций (Keskkonnaagentuur, FMI). «—» — данных недостаточно.\n\n";
  if (cov) { const ds = cov.days.filter(z => z.d >= from && z.d <= to), r = ds.reduce((n, z) => n + z.runs, 0), e = ds.reduce((n, z) => n + z.exp, 0);
    md += "Полнота сбора: " + r + " из " + e + " ожидаемых запусков (" + (e ? Math.round(r / e * 100) : 0) + "%), самый длинный перерыв " + Math.max(0, ...ds.map(z => z.maxGap)) + " мин.\n\n"; }
  md += "| Город | Источник | t MAE/RMSE/bias, °C (n) | POD | FAR | CSI | осадки n (нет данных) | начало: ошибка, мин (n) / в окне | конец, мин | тип | доступность |\n|---|---|---|---|---|---|---|---|---|---|---|\n";
  for (const city of ["all", ...cities]) for (const s of [...SRC, "obs"]) {
    const S = summarize(inP.filter(c => (city === "all" || c.c === city) && c.s === s));
    if (!S.av.n) continue;
    md += "| " + city + " | " + s + " | " + (S.t.all.mae != null ? f(S.t.all.mae) + " / " + f(S.t.all.rmse) + " / " + f(S.t.all.bias) : "—") + " (" + S.t.all.n + ") | " +
      pc(S.p.pod) + " | " + pc(S.p.far) + " | " + pc(S.p.csi) + " | " + S.p.n + " (" + S.p.unk + ") | " + f(S.on.mae) + " (" + S.on.n + ") / " + pc(S.on.inWin) + " | " + f(S.end.mae) + " | " + pc(S.type.acc) + " | " + pc(S.av.ok) + " |\n";
  }
  return md;
}

// Полнота сбора: GitHub запускает расписание с задержками и пропусками — фиксируем каждый пропуск.
// Ожидается запуск раз в CADENCE_MIN минут; интервал больше 1,5 шага — пропущенные запуски.
function coverage(runs, nowS) {
  const step = CADENCE_MIN * 60, days = new Map(), gaps = [];
  const day = t => new Date(t * 1000).toISOString().slice(0, 10);
  const D = d => { if (!days.has(d)) days.set(d, { d, runs: 0, exp: 0, missed: 0, maxGap: 0, dur: 0, durN: 0 }); return days.get(d); };
  if (!runs.length) return { cadenceMin: CADENCE_MIN, days: [], gaps: [], total: { runs: 0, exp: 0, missed: 0 } };
  // ожидаемое число запусков по дням — от первого запуска до «сейчас»
  for (let t = runs[0].run; t <= nowS; t += step) D(day(t)).exp++;
  runs.forEach((r, i) => {
    const z = D(day(r.run)); z.runs++;
    if (r.dur != null) { z.dur += r.dur; z.durN++; }
    const nx = i + 1 < runs.length ? runs[i + 1].run : nowS, gap = (nx - r.run) / 60;
    if (gap > CADENCE_MIN * 1.5) {
      const missed = Math.round(gap / CADENCE_MIN) - 1;
      z.missed += missed; z.maxGap = Math.max(z.maxGap, Math.round(gap));
      gaps.push([r.run, i + 1 < runs.length ? nx : null, missed]);
    }
  });
  const list = [...days.values()].map(z => ({ d: z.d, runs: z.runs, exp: z.exp, missed: z.missed, maxGap: z.maxGap, dur: z.durN ? Math.round(z.dur / z.durN) : null }));
  const total = list.reduce((a, z) => ({ runs: a.runs + z.runs, exp: a.exp + z.exp, missed: a.missed + z.missed }), { runs: 0, exp: 0, missed: 0 });
  // в stats.json — последние 200 пропусков (полный список восстанавливается из runs/*.jsonl)
  return { cadenceMin: CADENCE_MIN, days: list, gaps: gaps.slice(-200), total };
}
// Первое и последнее наблюдение станций (по всем городам)
function obsSpan(runs) {
  let a = null, b = null;
  for (const r of runs) for (const k in r.c) { const o = r.c[k].obs || {}; for (const x of [o.t, o.p]) if (x && x.at) { if (a == null || x.at < a) a = x.at; if (b == null || x.at > b) b = x.at; } }
  return { first: a, last: b };
}
function dirBytes(d) { try { return fs.readdirSync(d).reduce((n, f) => n + fs.statSync(path.join(d, f)).size, 0); } catch (e) { return 0; } }

function main() {
  const dir = process.argv[2] || "monitor-data", nowS = Math.round(Date.now() / 1000);
  const runs = load(dir);
  const cells = compute(runs, nowS);
  const cities = [...new Set(runs.flatMap(r => Object.keys(r.c)))];
  const cov = coverage(runs, nowS), span = obsSpan(runs);
  const algs = [...new Set(runs.map(r => r.a))].map(id => { const v = ALG.REG.versions.find(x => x.id === id); return { id, from: v ? v.from : null, note: v ? v.note : "не зарегистрирована" }; });
  const meta = { schema: SCHEMA, method: METHOD, gen: nowS, runs: runs.length,
    first: runs.length ? runs[0].run : null, last: runs.length ? runs[runs.length - 1].run : null,  // первый/последний запуск
    obsFirst: span.first, obsLast: span.last,                                                         // первое/последнее наблюдение станций
    algs, versions: [...new Set(runs.map(r => r.v))], cities, sources: [...SRC, "obs"], minN: MIN_N, hor: HOR,
    size: { runsBytes: dirBytes(path.join(dir, "runs")), runsFiles: fs.existsSync(path.join(dir, "runs")) ? fs.readdirSync(path.join(dir, "runs")).length : 0,
      repoKB: +process.env.REPO_KB || null },
    legend: "cells: d день (UTC), c город, s источник, a версия алгоритма, v версия сайта; tn/ta/ts/tb — число, сумма |ошибки|, сумма квадратов, сумма ошибок температуры по заблаговременности, ч; " +
      "h/m/f/cn — попадание/пропуск/ложная тревога/верное «нет» для осадков за 60 мин, un — нет наблюдений; on/onA/onB — число, сумма |ошибки| и ошибок времени начала, мин; inW — начало в предсказанном окне; " +
      "onMiss — начало не предсказано; en/enA/enB — конец осадков; ty/tyOk — тип осадков; av/avOk — запусков/источник доступен; age/ageN — суммарный возраст данных, мин." };
  const out = { meta, coverage: cov, cells };
  let json = JSON.stringify(out);
  meta.size.statsBytes = json.length; json = JSON.stringify(out);
  fs.writeFileSync(path.join(dir, "stats.json"), json);
  // недельный отчёт: раз в 7 дней от первого запуска
  if (runs.length && process.argv.includes("--report")) {
    const rdir = path.join(dir, "reports"); fs.mkdirSync(rdir, { recursive: true });
    const have = fs.readdirSync(rdir).filter(f => f.endsWith(".md")).sort(), last = have.length ? Date.parse(have[have.length - 1].slice(0, 10)) / 1000 : runs[0].run;
    if (nowS - last >= 7 * 86400) {
      const to = new Date(nowS * 1000).toISOString().slice(0, 10), from = new Date((nowS - 7 * 86400) * 1000).toISOString().slice(0, 10);
      fs.writeFileSync(path.join(rdir, to + ".md"), report(cells, from, to, cities, cov));
      console.log("report", to);
    }
  }
  console.log("stats: runs", runs.length, "cells", cells.length, "coverage", cov.total.runs + "/" + cov.total.exp, "missed", cov.total.missed, "bytes", meta.size.statsBytes);
}
if (require.main === module) main();
module.exports = { observed, stateAt, onsetObs, endObs, compute, summarize, fc, report, obsIndex, coverage, load };
