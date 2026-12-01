// Радарный движок «Погоды»: одна и та же оценка осадков для всего сайта (и тот же алгоритм в Android).
// Чистые функции без сети: на вход — сетки силы осадков вокруг места, на выход — «идёт / придёт / не придёт».
//
// Сетка: N×N клеток по KM км, центр — место, строки сверху вниз (север → юг), столбцы с запада на восток.
// Значение клетки: −1 — радар здесь не измеряет (вне зоны), 0 — сухо, 1…9 — класс силы осадков (CLS).
(function (root) {
  "use strict";
  const N = 120, KM = 2, S = 25;           // 240 × 240 км, поиск сдвига до ±50 км за полчаса
  const CLS = [0.1, 0.3, 0.5, 1, 2, 4, 8, 16, 50]; // мм/ч — те же ступени, что у шкалы Keskkonnaagentuur
  const MID = [0, 0.2, 0.4, 0.7, 1.5, 3, 6, 12, 30, 60]; // типичная сила для класса, мм/ч
  const HORIZON = 120;     // мин: дальше этого радарный прогноз времени не даёт

  const cls = mmh => { let k = 0; while (k < CLS.length && mmh >= CLS[k]) k++; return k; };
  // отражаемость → мм/ч (Маршалл — Палмер, Z = 200·R^1,6); FMI: dBZ = 0,5·пиксель − 32
  const dbzToMmh = dbz => Math.pow(Math.pow(10, dbz / 10) / 200, 1 / 1.6);
  const fiPixelCls = v => (v >= 255 ? -1 : cls(dbzToMmh(0.5 * v - 32)));

  // Время кадра FMI из имени файла «…/202612011630_finland_…» (UTC) → unix-секунды
  function fmiKeyTime(key) {
    const s = key.split("/").pop();
    if (!/^\d{12}/.test(s)) return null;
    return Date.UTC(+s.slice(0, 4), +s.slice(4, 6) - 1, +s.slice(6, 8), +s.slice(8, 10), +s.slice(10, 12)) / 1000;
  }
  // Папки S3 (по дням UTC), нужные для последних 3 часов: после полуночи UTC — и вчерашняя
  function fmiDays(nowS) {
    const d = s => new Date(s * 1000).toISOString().slice(0, 10).replace(/-/g, "/");
    return new Date(nowS * 1000).getUTCHours() < 3 ? [d(nowS - 86400), d(nowS)] : [d(nowS)];
  }

  // Объединение радаров по клеткам: берём больший класс из тех радаров, что здесь измеряют
  function merge(grids) {
    const g = grids.filter(Boolean);
    if (!g.length) return null;
    const m = new Int8Array(N * N).fill(-1);
    for (const a of g) for (let i = 0; i < m.length; i++) if (a[i] > m[i]) m[i] = a[i];
    return m;
  }

  // Лучший сдвиг b относительно a (в клетках): максимум корреляции, только там, где измеряют оба кадра
  function bestShift(a, b) {
    let na = 0, nb = 0;
    for (let i = 0; i < a.length; i++) { if (a[i] > 0) na++; if (b[i] > 0) nb++; }
    if (na < 25 || nb < 25) return null;
    let best = null;
    for (let dy = -S; dy <= S; dy++) for (let dx = -S; dx <= S; dx++) {
      let n = 0, sa = 0, sb = 0, saa = 0, sbb = 0, sab = 0;
      const x0 = Math.max(0, -dx), x1 = Math.min(N, N - dx), y0 = Math.max(0, -dy), y1 = Math.min(N, N - dy);
      for (let y = y0; y < y1; y++) {
        const ra = y * N, rb = (y + dy) * N + dx;
        for (let x = x0; x < x1; x++) {
          const va = a[ra + x], vb = b[rb + x];
          if (va < 0 || vb < 0) continue;
          n++; sa += va; sb += vb; saa += va * va; sbb += vb * vb; sab += va * vb;
        }
      }
      const den = Math.sqrt((n * saa - sa * sa) * (n * sbb - sb * sb));
      if (!(den > 0)) continue;
      const sc = (n * sab - sa * sb) / den;
      if (!best || sc > best.sc) best = { dx, dy, sc };
    }
    return best && best.sc >= 0.3 ? best : null;
  }

  const vel = (sh, dtH) => ({ vx: sh.dx * KM / dtH, vy: -sh.dy * KM / dtH, sc: sh.sc }); // км/ч на восток / север

  // Движение по 2–3 кадрам (сейчас, −30 и −60 мин). unc — относительная неточность скорости.
  function motion(g0, g30, g60, dt1H, dt2H) {
    const s1 = g30 && g0 ? bestShift(g30, g0) : null;
    const s2 = g60 && g30 ? bestShift(g60, g30) : null;
    if (!s1 && !s2) return null;
    let v, unc, n = 1;
    if (s1 && s2) {
      const a = vel(s1, dt1H), b = vel(s2, dt2H);
      const sa = Math.hypot(a.vx, a.vy), sb = Math.hypot(b.vx, b.vy);
      const ang = Math.abs(((Math.atan2(a.vx, a.vy) - Math.atan2(b.vx, b.vy)) * 180 / Math.PI + 540) % 360 - 180);
      const agree = (sa < 8 && sb < 8) || (ang <= 45 && Math.min(sa, sb) / Math.max(sa, sb, 1e-6) >= 0.6);
      if (agree) { v = { vx: (a.vx + b.vx) / 2, vy: (a.vy + b.vy) / 2, sc: Math.min(a.sc, b.sc) }; unc = 0.2; n = 2; }
      else { v = a; unc = 0.45; }                // два получаса не совпали — берём последний, неточность большая
    } else { v = vel(s1 || s2, s1 ? dt1H : dt2H); unc = 0.3; }
    if (v.sc < 0.5) unc += 0.1;
    const kmh = Math.hypot(v.vx, v.vy);
    return { kmh, from: ((Math.atan2(v.vx, v.vy) * 180 / Math.PI) + 180 + 360) % 360, vx: v.vx, vy: v.vy, unc: Math.min(0.5, unc), n };
  }

  // Движение по нескольким радарам: sets — { name: [g0, g30, g60] }. Сначала по объединённой сетке;
  // если там сдвиг не найден (разные радары видят слабые осадки по-разному) — по каждому радару отдельно,
  // берём самый надёжный (больше пар кадров, меньше неточность).
  function motionMulti(sets, dt1H, dt2H) {
    const names = Object.keys(sets).filter(k => sets[k] && sets[k][0] && sets[k][1]);
    if (!names.length) return null;
    const all60 = names.every(k => sets[k][2]);
    const mergedAt = j => merge(names.map(k => sets[k][j]));
    if (names.length > 1) {
      const m = motion(mergedAt(0), mergedAt(1), all60 ? mergedAt(2) : null, dt1H, dt2H);
      if (m) return { ...m, by: names };
    }
    let best = null;
    for (const k of names) {
      const m = motion(sets[k][0], sets[k][1], sets[k][2] || null, dt1H, dt2H);
      if (m && (!best || m.n > best.n || (m.n === best.n && m.unc < best.unc))) best = { ...m, by: [k] };
    }
    return best;
  }

  // Округление времени прибытия: наружу до 5 минут; узкий интервал расширяем до 10 минут
  function etaRange(lo, hi) {
    let a = Math.max(5, Math.floor(lo / 5) * 5), b = Math.max(a, Math.ceil(hi / 5) * 5);
    if (b - a < 10) { const c = (a + b) / 2; a = Math.max(5, Math.floor((c - 5) / 5) * 5); b = a + 10; }
    return [a, b];
  }

  // Главная оценка. g — объединённая сетка последнего кадра; mv — движение; ageMin — возраст кадра;
  // nc — прогноз радара Keskkonnaagentuur в точке { startMin, cls } (если есть), ncHorizon — его дальность, мин.
  function analyse(g, mv, ageMin, nc, ncHorizon) {
    const c = N / 2, at = (x, y) => (x < 0 || y < 0 || x >= N || y >= N ? -1 : g[y * N + x]);
    const out = { cov: at(c, c) >= 0, wetNow: false, nowCls: 0, arr: null, away: false, near: false, far: null };
    if (!out.cov) return out;
    // «идёт сейчас»: хотя бы 3 из 9 клеток вокруг места (6 × 6 км)
    let wet = 0, mx = 0;
    for (let y = -1; y <= 1; y++) for (let x = -1; x <= 1; x++) { const v = at(c + x, c + y); if (v > 0) { wet++; mx = Math.max(mx, v); } }
    if (wet >= 3) { out.wetNow = true; out.nowCls = mx; return out; }
    // осадки рядом (в 30 км) — для текста «рядом идёт, но мимо»
    for (let y = -15; y <= 15 && !out.near; y++) for (let x = -15; x <= 15; x++) if (at(c + x, c + y) > 0) { out.near = true; break; }

    let motionArr = null;
    if (mv && mv.kmh >= 5) {
      const ux = -mv.vx / mv.kmh, uy = mv.vy / mv.kmh;  // против движения: на экране y растёт к югу
      let k0 = null, kc = 0;
      for (let k = 2; k < c && k0 == null; k++) {
        const w = Math.max(2, Math.round(k * 0.27));   // коридор расширяется: ±15° неточности направления
        for (let j = -w; j <= w; j++) {
          const x = Math.round(c + ux * k - uy * j), y = Math.round(c + uy * k + ux * j), v = at(x, y);
          if (v > 0) { k0 = k; kc = Math.max(kc, v); }
        }
      }
      if (k0 != null) {
        const dist = k0 * KM, mid = dist / mv.kmh * 60 - ageMin;
        const lo = dist / (mv.kmh * (1 + mv.unc)) * 60 - ageMin, hi = dist / (mv.kmh * (1 - mv.unc)) * 60 - ageMin;
        motionArr = { dist, lo: Math.max(0, lo), hi: Math.max(5, hi), mid, cls: kc };
      } else out.away = true;
    }
    const ncArr = nc && nc.startMin != null ? { lo: Math.max(0, nc.startMin - 10), hi: nc.startMin + 10, cls: nc.cls || 1 } : null;
    let arr = null;
    if (motionArr && ncArr && ncArr.lo <= 180) {
      // два способа: свой (по движению) и прогноз радара Keskkonnaagentuur — интервал охватывает оба
      arr = { dist: motionArr.dist, lo: Math.min(motionArr.lo, ncArr.lo), hi: Math.max(motionArr.hi, ncArr.hi), cls: Math.max(motionArr.cls, ncArr.cls), via: "both" };
      out.away = false;
    } else if (motionArr) arr = { ...motionArr, via: "motion" };
    else if (ncArr) { arr = { dist: null, lo: ncArr.lo, hi: ncArr.hi, cls: ncArr.cls, via: "nowcast" }; out.away = false; }
    else if (mv && mv.kmh >= 5 && ncHorizon) out.away = true;
    if (arr) {
      const [a, b] = etaRange(arr.lo, arr.hi);
      arr.min = a; arr.max = b;
      arr.sure = b - a <= 20;
      arr.open = false;
      // Радар отвечает только за ближайшие 2 часа (HORIZON):
      // начало позже — время не называем («идёт к вам»); конец интервала позже — «не раньше чем через a мин»
      if (a > HORIZON) { out.far = arr.dist; arr = null; }
      else if (b > HORIZON) { arr.max = HORIZON; arr.open = true; arr.sure = false; }
    }
    out.arr = arr;
    return out;
  }

  // Диагностика прогнозов: каждая оценка «приход» сохраняется (не чаще раза в 15 мин на место),
  // а позже сверяется с радаром: o — кадр, где осадки уже идут; lc — последний кадр «ещё сухо»
  // (настоящее начало — между lc и o); o = −1 — за окном прогноза + 60 мин осадки не пришли.
  const DIAG_MAX = 50;
  function diagUpdate(log, r) {
    log = Array.isArray(log) ? log.slice() : [];
    for (const e of log) {
      if (e.k !== r.k || e.o != null) continue;
      if (r.st === "wet" && r.at != null && r.at > e.at) e.o = r.at;
      else if (r.now > e.t + 60 * 60) e.o = -1;
      else if (r.at != null && r.at > (e.lc || 0) && r.st !== "err" && r.st !== "stale" && r.st !== "nocov") e.lc = r.at;
    }
    if (r.st === "arr" && r.arr) {
      const last = log.filter(e => e.k === r.k).pop();
      if (!last || r.now - last.m >= 15 * 60)
        log.push({ k: r.k, n: r.n, src: r.src, m: Math.round(r.now), at: r.at, age: Math.round(r.age), u: r.used,
          f: Math.round(r.now + r.arr.min * 60), t: Math.round(r.now + r.arr.max * 60), op: !!r.arr.open, s: !!r.arr.sure, v: r.arr.via });
    }
    return log.slice(-DIAG_MAX);
  }

  const api = { N, KM, S, CLS, MID, HORIZON, diagUpdate, cls, dbzToMmh, fiPixelCls, merge, bestShift, motion, motionMulti, etaRange, analyse, fmiKeyTime, fmiDays };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  root.RadarEngine = api;
})(typeof globalThis !== "undefined" ? globalThis : this);
