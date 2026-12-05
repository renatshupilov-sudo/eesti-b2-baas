// Сумма суточных ячеек мониторинга → метрики. Общий код для tools/monitor-stats.js и страницы /weather/statistics/.
(function (root) {
  "use strict";
  const HOR = [1, 3, 6, 12, 24];                 // заблаговременность прогноза температуры, ч
  const MIN_N = { t: 20, p: 30, on: 5 };          // меньше — «недостаточно данных», метрика не считается
  function cell() { return { tn: {}, ta: {}, ts: {}, tb: {}, h: 0, m: 0, f: 0, cn: 0, un: 0, on: 0, onA: 0, onB: 0, inW: 0, onMiss: 0, en: 0, enA: 0, enB: 0, ty: 0, tyOk: 0, av: 0, avOk: 0, age: 0, ageN: 0 }; }
  // Итог за период: сумма ячеек → метрики (null, если данных мало)
  function summarize(cells) {
    const z = cell();
    for (const c of cells) for (const k in z) { if (typeof z[k] === "number") z[k] += c[k] || 0; else for (const h in c[k] || {}) z[k][h] = (z[k][h] || 0) + c[k][h]; }
    const out = { n: {}, t: {} };
    let tn = 0, ta = 0, ts = 0, tb = 0;
    for (const h of HOR) { const n = z.tn[h] || 0; tn += n; ta += z.ta[h] || 0; ts += z.ts[h] || 0; tb += z.tb[h] || 0;
      out.t[h] = n >= MIN_N.t ? { n, mae: z.ta[h] / n, rmse: Math.sqrt(z.ts[h] / n), bias: z.tb[h] / n } : { n }; }
    out.t.all = tn >= MIN_N.t ? { n: tn, mae: ta / tn, rmse: Math.sqrt(ts / tn), bias: tb / tn } : { n: tn };
    const pn = z.h + z.m + z.f + z.cn;
    out.p = { n: pn, h: z.h, m: z.m, f: z.f, cn: z.cn, unk: z.un };
    if (pn >= MIN_N.p) Object.assign(out.p, { pod: z.h + z.m ? z.h / (z.h + z.m) : null, far: z.h + z.f ? z.f / (z.h + z.f) : null, csi: z.h + z.m + z.f ? z.h / (z.h + z.m + z.f) : null });
    out.on = { n: z.on, miss: z.onMiss }; if (z.on >= MIN_N.on) Object.assign(out.on, { mae: z.onA / z.on, bias: z.onB / z.on, inWin: z.inW / z.on });
    out.end = { n: z.en }; if (z.en >= MIN_N.on) Object.assign(out.end, { mae: z.enA / z.en, bias: z.enB / z.en });
    out.type = { n: z.ty }; if (z.ty >= MIN_N.on) out.type.acc = z.tyOk / z.ty;
    out.av = { n: z.av, ok: z.av ? z.avOk / z.av : null, ageN: z.ageN, age: z.ageN ? z.age / z.ageN : null };
    return out;
  }
  const api = { HOR, MIN_N, cell, summarize };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  root.WxSummary = api;
})(typeof globalThis !== "undefined" ? globalThis : this);
