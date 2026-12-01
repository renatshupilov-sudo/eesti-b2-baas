// Тесты радарного движка: node weather/tests/radar-engine.test.js
const assert = require("assert");
const RE = require("../radar-engine.js");
const { N } = RE;
const c = N / 2;
let failed = 0;
function test(name, fn) {
  try { fn(); console.log("ok   " + name); } catch (e) { failed++; console.log("FAIL " + name + "\n     " + e.message); }
}
// пустая сетка: −1 — радар не измеряет, 0 — сухо
const grid = (v = 0) => new Int8Array(N * N).fill(v);
// прямоугольник осадков с центром (cx, cy) в клетках
function blob(g, cx, cy, w, h, v = 3) {
  for (let y = cy - h; y <= cy + h; y++) for (let x = cx - w; x <= cx + w; x++) if (x >= 0 && y >= 0 && x < N && y < N) g[y * N + x] = v;
  return g;
}
// полоса осадков, идущая с северо-запада: смещение на k клеток к юго-востоку
const field = k => { const g = grid(); blob(g, 30 + k, 30 + k, 8, 8, 4); blob(g, 15 + k, 45 + k, 5, 5, 2); return g; };

test("классы силы осадков", () => {
  assert.strictEqual(RE.cls(0), 0);
  assert.strictEqual(RE.cls(0.1), 1);
  assert.strictEqual(RE.cls(1.2), 4);
  assert.strictEqual(RE.cls(60), 9);
});
test("FMI: 255 — вне зоны, 0 — сухо, 7 dBZ ≈ 0,1 мм/ч", () => {
  assert.strictEqual(RE.fiPixelCls(255), -1);
  assert.strictEqual(RE.fiPixelCls(0), 0);
  assert.strictEqual(RE.fiPixelCls((20 + 32) * 2), RE.cls(RE.dbzToMmh(20)));
  assert(Math.abs(RE.dbzToMmh(7) - 0.1) < 0.01);
});
test("объединение: где EE не измеряет, берётся FI; где оба — больший класс", () => {
  const ee = grid(-1), fi = grid(0);
  ee[0] = 0; fi[0] = 5;           // EE сухо, FI видит осадки → 5
  ee[1] = 3; fi[1] = -1;          // FI не измеряет → 3
  fi[2] = -1;                     // никто не измеряет → −1
  const m = RE.merge([ee, fi]);
  assert.deepStrictEqual([m[0], m[1], m[2], m[3]], [5, 3, -1, 0]);
});
test("отсутствие радара ≠ отсутствие осадков: вне зоны — cov=false", () => {
  const a = RE.analyse(grid(-1), null, 5, null, 0);
  assert.strictEqual(a.cov, false);
  assert.strictEqual(a.wetNow, false);
  assert.strictEqual(a.arr, null);
});
test("идёт сейчас", () => {
  const a = RE.analyse(blob(grid(), c, c, 3, 3, 4), null, 5, null, 0);
  assert.strictEqual(a.wetNow, true);
  assert.strictEqual(a.nowCls, 4);
});
test("движение с северо-запада по трём кадрам (−60, −30, 0 мин)", () => {
  const mv = RE.motion(field(10), field(5), field(0), 0.5, 0.5);
  assert(mv, "движение не найдено");
  assert(Math.abs(mv.from - 315) < 10, "направление " + mv.from);
  assert(Math.abs(mv.kmh - Math.hypot(5, 5) * RE.KM / 0.5) < 3, "скорость " + mv.kmh); // 5 клеток по диагонали за 30 мин
  assert.strictEqual(mv.n, 2);
  assert(mv.unc <= 0.3);
});
test("время прихода — интервал, кратный 5 минутам, а не точная минута", () => {
  const g = grid(); blob(g, c - 15, c - 15, 6, 6, 3); // осадки в ~40 км на северо-запад
  const mv = { kmh: 40, from: 315, vx: 40 * Math.sin(135 * Math.PI / 180), vy: 40 * Math.cos(135 * Math.PI / 180), unc: 0.25, n: 2 };
  const a = RE.analyse(g, mv, 5, null, 0);
  assert(a.arr, "приход не найден");
  assert.strictEqual(a.arr.min % 5, 0);
  assert.strictEqual(a.arr.max % 5, 0);
  assert(a.arr.max - a.arr.min >= 10);
  assert(a.arr.min >= 20 && a.arr.max <= 90, a.arr.min + "–" + a.arr.max);
});
test("два способа (движение и прогноз EE) — один общий интервал", () => {
  const g = grid(); blob(g, c - 15, c - 15, 6, 6, 3);
  const mv = { kmh: 40, from: 315, vx: 28.3, vy: -28.3, unc: 0.2, n: 2 };
  const a = RE.analyse(g, mv, 5, { startMin: 85, cls: 2 }, 90);
  assert.strictEqual(a.arr.via, "both");
  assert(a.arr.min <= 50 && a.arr.max >= 95, a.arr.min + "–" + a.arr.max); // охватывает и ~50, и 85 ± 10 минут
  assert.strictEqual(a.arr.sure, false);
});
test("осадки рядом, но движутся мимо — away", () => {
  const g = grid(); blob(g, c + 10, c - 10, 3, 3, 3); // на северо-востоке, движение с запада
  const mv = { kmh: 40, from: 270, vx: 40, vy: 0, unc: 0.2, n: 2 };
  const a = RE.analyse(g, mv, 5, null, 0);
  assert.strictEqual(a.arr, null);
  assert.strictEqual(a.away, true);
  assert.strictEqual(a.near, true);
});
test("далеко (> 2 ч) — без времени", () => {
  const g = grid(); blob(g, 2, c, 2, 4, 3); // 116 км на запад
  const mv = { kmh: 30, from: 270, vx: 30, vy: 0, unc: 0.2, n: 2 };
  const a = RE.analyse(g, mv, 5, null, 0);
  assert.strictEqual(a.arr, null);
  assert(a.far > 100);
});
test("кадры без осадков — движения нет (не выдумываем)", () => {
  assert.strictEqual(RE.motion(grid(), grid(), grid(), 0.5, 0.5), null);
});
test("противоречие: EE сухо, FI видит осадки в 30 км — приход по объединённой сетке", () => {
  const ee = grid(0), fi = grid(0);
  blob(fi, c - 15, c, 3, 3, 3);
  const g = RE.merge([ee, fi]), mv = { kmh: 30, from: 270, vx: 30, vy: 0, unc: 0.2, n: 2 };
  const a = RE.analyse(g, mv, 0, null, 0);
  assert(a.arr && a.arr.min <= 60, JSON.stringify(a.arr));
});
test("несколько радаров: объединение не даёт сдвига — берётся отдельный радар", () => {
  // EE видит случайные слабо связанные пятна, FI — ясное движение; по объединённой сетке сдвиг не находится
  let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  const noise = () => { const g = grid(); for (let i = 0; i < N * N; i++) if (rnd() < 0.15) g[i] = 9; return g; };
  const mv = RE.motionMulti({ ee: [noise(), noise(), noise()], fi: [field(10), field(5), field(0)] }, 0.5, 0.5);
  assert(mv, "движение не найдено");
  assert(Math.abs(mv.from - 315) < 10, "направление " + mv.from);
  assert.deepStrictEqual(mv.by, ["fi"]);
});
test("несколько радаров: без кадра −30 мин движения нет", () => {
  assert.strictEqual(RE.motionMulti({ ee: [field(0), null, null] }, 0.5, 0.5), null);
});
test("2 h piir: algus ≤ 120 min, lõpp hiljem → avatud vahemik «mitte varem kui», max = 120", () => {
  // Jõhvi juhtum (110–175 min): radar vastutab vaid 2 h eest, lõppu üle 120 min ei näidata
  const g = grid(); blob(g, c - 35, c, 3, 4, 3);
  const a = RE.analyse(g, { kmh: 30, from: 270, vx: 30, vy: 0, unc: 0.2, n: 2 }, 5, null, 0);
  assert(a.arr, "приход не найден");
  assert.strictEqual(a.arr.open, true);
  assert.strictEqual(a.arr.max, RE.HORIZON);
  assert.strictEqual(a.arr.sure, false);
  assert(a.arr.min <= RE.HORIZON && a.arr.min >= 90, String(a.arr.min));
});
test("2 h piir: täielikult 2 h sees → suletud vahemik", () => {
  const g = grid(); blob(g, c - 15, c - 15, 6, 6, 3);
  const mv = { kmh: 40, from: 315, vx: 40 * Math.sin(135 * Math.PI / 180), vy: 40 * Math.cos(135 * Math.PI / 180), unc: 0.25, n: 2 };
  const a = RE.analyse(g, mv, 5, null, 0);
  assert.strictEqual(a.arr.open, false);
  assert(a.arr.max <= RE.HORIZON);
});
test("FMI failinimi: aeg on UTC", () => {
  assert.strictEqual(RE.fmiKeyTime("2026/12/01/202612010005_finland_cappi_600_dbzh_finrad_qc.tif"), Date.UTC(2026, 11, 1, 0, 5) / 1000);
  assert.strictEqual(RE.fmiKeyTime("2026/12/01/readme.txt"), null);
});
test("FMI päevakaustad: esimesel 3 UTC tunnil ka eilne (ka aasta vahetus)", () => {
  assert.deepStrictEqual(RE.fmiDays(Date.UTC(2026, 11, 1, 2, 59) / 1000), ["2026/11/30", "2026/12/01"]);
  assert.deepStrictEqual(RE.fmiDays(Date.UTC(2026, 11, 1, 3, 0) / 1000), ["2026/12/01"]);
  assert.deepStrictEqual(RE.fmiDays(Date.UTC(2027, 0, 1, 0, 10) / 1000), ["2026/12/31", "2027/01/01"]);
});
test("suve-/talveaeg: arvutus epohhisekundites, kohalik kell ainult kuvamisel", () => {
  // sama vorming nagu index.html timeFmt (timeZone: Europe/Tallinn)
  const f = new Intl.DateTimeFormat("et", { hour: "2-digit", minute: "2-digit", hour12: false, timeZone: "Europe/Tallinn" });
  const hm = s => f.format(new Date(s * 1000));
  const spring = Date.UTC(2027, 2, 28, 0, 50) / 1000;   // 02:50 EET, kell 03:00 → 04:00
  assert.strictEqual(hm(spring), "02:50");
  assert.strictEqual(hm(spring + 30 * 60), "04:20");    // 30 min hiljem, mitte 03:20
  const autumn = Date.UTC(2027, 9, 31, 0, 50) / 1000;   // 03:50 EEST, kell 04:00 → 03:00
  assert.strictEqual(hm(autumn), "03:50");
  assert.strictEqual(hm(autumn + 30 * 60), "03:20");
});
test("diagnostika: prognoos salvestub ja hiljem võrreldakse radariga", () => {
  const arr = { min: 75, max: 125 > RE.HORIZON ? RE.HORIZON : 125, open: true, sure: false, via: "motion" };
  const base = { k: "59.38,28.19", n: "Narva", src: "web", used: ["ee", "fi"], age: 8 };
  let log = RE.diagUpdate([], { ...base, st: "arr", now: 10000, at: 9500, arr });
  assert.strictEqual(log.length, 1);
  assert.strictEqual(log[0].f, 10000 + 75 * 60);
  assert.strictEqual(log[0].op, true);
  log = RE.diagUpdate(log, { ...base, st: "arr", now: 10600, at: 10100, arr });   // 10 min hiljem — uut kirjet ei tule
  assert.strictEqual(log.length, 1);
  assert.strictEqual(log[0].lc, 10100);
  log = RE.diagUpdate(log, { ...base, st: "wet", now: 15000, at: 14500 });
  assert.strictEqual(log[0].o, 14500);                                            // algus vahemikus lc…o
  let miss = RE.diagUpdate([], { ...base, st: "arr", now: 0, at: 0, arr: { min: 10, max: 20, via: "motion" } });
  miss = RE.diagUpdate(miss, { ...base, st: "dry", now: 20 * 60 + 3601, at: 20 * 60 + 3000 });
  assert.strictEqual(miss[0].o, -1);
  let many = [];
  for (let i = 0; i < 60; i++) many = RE.diagUpdate(many, { ...base, st: "arr", now: i * 1000, at: i * 1000, arr });
  assert.strictEqual(many.length, 50);
});
console.log(failed ? failed + " FAILED" : "all passed");
process.exit(failed ? 1 : 0);
