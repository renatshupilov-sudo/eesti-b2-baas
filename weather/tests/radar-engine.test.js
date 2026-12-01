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
console.log(failed ? failed + " FAILED" : "all passed");
process.exit(failed ? 1 : 0);
