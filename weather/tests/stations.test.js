// Тесты станций и мониторинга: node weather/tests/stations.test.js
const assert = require("assert");
const S = require("../stations.js");
const M = require("../../tools/monitor-stats.js");
let failed = 0;
function test(name, fn) {
  try { fn(); console.log("ok   " + name); } catch (e) { failed++; console.log("FAIL " + name + "\n     " + e.message); }
}
const NOW = Date.parse("2026-12-02T06:20:00Z") / 1000;
const iso = s => new Date(s * 1000).toISOString().replace(".000", "");
const aeg = s => iso(s).replace("T", " ").replace("Z", "");
// строка hetkeilm (как в WFS geoserver)
const eeRow = (id, name, lat, lon, paring, time, p) => ({ type: "Feature", geometry: { type: "Point", coordinates: [lon, lat] },
  properties: Object.assign({ ID: id, Jaam: name, tyyp: "AJ", paring, Time: iso(time) }, p) });
const H6 = Date.parse("2026-12-02T06:00:00Z") / 1000, H5 = H6 - 3600;

test("EE: новый час ещё пустой → берём прошлый час из другого набора, со своим временем", () => {
  const list = S.parseEE({ features: [
    eeRow(55, "Narva", 59.39, 28.11, 1023, H6, { tains: null, ws10ma: null }),
    eeRow(55, "Narva", 59.39, 28.11, 11, H5, { tains: 1.5, ws10ma: 4.7, wd10ma: 200, rhins: 98 }),
  ] });
  assert.strictEqual(list.length, 1);
  const v = list[0].v;
  assert.strictEqual(v.t.v, 1.5);
  assert.strictEqual(v.t.at, H5);                     // возраст — честный (прошлый час)
  assert.strictEqual(v.ws.v, 4.7);
  assert.strictEqual(v.wd.v, 200);
});
test("EE: значения — строки с запятой; новое непустое значение важнее старого", () => {
  const list = S.parseEE({ features: [
    eeRow(1, "A", 59, 25, 11, H5, { tains: "1,5" }),
    eeRow(1, "A", 59, 25, 1023, H6, { tains: "2,25", tains_aeg: aeg(H6 + 120) }),
  ] });
  assert.strictEqual(list[0].v.t.v, 2.25);
  assert.strictEqual(list[0].v.t.at, H6 + 120);
});
test("EE: отсутствующая величина не превращается в 0", () => {
  const v = S.parseEE({ features: [eeRow(2, "B", 59, 25, 999, H6, { tains: 3, pr1hs: null, vis1ma: "" })] })[0].v;
  assert.strictEqual(v.pr1h, undefined);
  assert.strictEqual(v.vis, undefined);
});
test("EE: строки без координат и вне региона пропускаются", () => {
  const f = eeRow(3, "C", 59, 25, 999, H6, { tains: 1 }); f.geometry = null;
  assert.strictEqual(S.parseEE({ features: [f, eeRow(4, "D", 0, 0, 999, H6, { tains: 1 })] }).length, 0);
});
test("EE: направление ветра другого часа, чем скорость, не используется", () => {
  const v = S.parseEE({ features: [
    eeRow(5, "E", 59, 25, 11, H5, { ws10ma: 3, wd10ma: 90 }),
    eeRow(5, "E", 59, 25, 1023, H6, { ws10ma: 5, wd10ma: null }),
  ] })[0].v;
  assert.strictEqual(v.ws.v, 5);
  assert.strictEqual(v.wd, undefined);
});

const st = (id, lat, lon, v, src = "ee", f = 1) => ({ id, src, name: id, lat, lon, f, v });
const val = (x, at = NOW - 600) => ({ v: x, at });
test("выбор: ближайшая свежая станция; устаревшая пропускается", () => {
  const list = [st("near-old", 59.38, 28.19, { t: val(1, NOW - 200 * 60) }), st("far-ok", 59.45, 28.19, { t: val(2) })];
  const p = S.pick(list, 59.3772, 28.1903, NOW);
  assert.strictEqual(p.main.st.id, "far-ok");
});
test("выбор: нет станции в 30 км → станция для «Сейчас» не выбирается (сайт берёт модель)", () => {
  const p = S.pick([st("x", 59.9, 28.19, { t: val(1) })], 59.3772, 28.1903, NOW);
  assert(!p.main || p.main.d > S.MAX_KM);
});
test("выбор: ручная станция — другие станции не подмешиваются", () => {
  const list = [st("a", 59.38, 28.19, { t: val(1) }), st("b", 59.39, 28.2, { t: val(2), rh: val(90) })];
  const p = S.pick(list, 59.3772, 28.1903, NOW, "a");
  assert.strictEqual(p.main.st.id, "a");
  assert.strictEqual(p.by.rh, undefined);
});
test("выбор: величины нет у главной станции → берётся у другой и помечается", () => {
  const list = [st("a", 59.38, 28.19, { t: val(1) }), st("b", 59.40, 28.2, { t: val(2), rh: val(90) })];
  const p = S.pick(list, 59.3772, 28.1903, NOW);
  assert.strictEqual(p.main.st.id, "a");
  assert.strictEqual(p.by.rh.st.id, "b");
  assert.strictEqual(p.by.rh.same, false);
});
test("выбор: дорожная станция не берётся для температуры воздуха «Сейчас»", () => {
  const p = S.pick([st("road:1", 59.3772, 28.1903, { t: val(1) }, "road")], 59.3772, 28.1903, NOW);
  assert(!p.main);
});
test("осадки: нет датчика → unknown (не «сухо»)", () => {
  assert.strictEqual(S.precipObs(st("a", 59, 25, { t: val(1) }), NOW).state, "unknown");
  assert.strictEqual(S.precipObs(st("f", 59, 25, { t: val(1) }, "fi"), NOW).state, "unknown");
});
test("осадки: EE — явление, осадки за час, сухо", () => {
  assert.strictEqual(S.precipObs(st("a", 59, 25, { wx: { en: "Light snow shower", at: NOW - 600 } }), NOW).kind, "snow");
  assert.strictEqual(S.precipObs(st("a", 59, 25, { wx: { en: "Drifting snow", at: NOW - 600 } }), NOW).state, "no");
  assert.strictEqual(S.precipObs(st("a", 59, 25, { pr1h: val(0.4) }), NOW).state, "recent");
  assert.strictEqual(S.precipObs(st("a", 59, 25, { pr1h: val(0) }), NOW).state, "no");
  assert.strictEqual(S.precipObs(st("a", 59, 25, { pr1h: val(0.4, NOW - 300 * 60) }), NOW).state, "unknown");   // устарело
});
test("осадки: FMI wawa", () => {
  assert.strictEqual(S.precipObs(st("f", 59, 25, { wx: { code: 71, at: NOW - 300 } }, "fi"), NOW).kind, "snow");
  assert.strictEqual(S.precipObs(st("f", 59, 25, { wx: { code: 21, at: NOW - 300 } }, "fi"), NOW).state, "recent");
  assert.strictEqual(S.precipObs(st("f", 59, 25, { wx: { code: 0, at: NOW - 300 } }, "fi"), NOW).state, "no");
});
test("сравнение с моделью: только тот же момент; порыв FMI (10 мин) не сравнивается с часовым", () => {
  const c = { hourly: { time: [H6], temperature_2m: [1.2], wind_gusts_10m: [9] }, minutely_15: { time: [NOW - 300], temperature_2m: [1.4], wind_gusts_10m: [8] } };
  assert.strictEqual(S.modelAt(c, "t", { v: 1, at: H6 + 60 }).v, 1.2);
  assert.strictEqual(S.modelAt(c, "t", { v: 1, at: H6 + 30 * 60 }), null);
  assert.strictEqual(S.modelAt(c, "wg", { v: 7, at: H6, gw: 60 }).v, 9);
  assert.strictEqual(S.modelAt(c, "wg", { v: 7, at: NOW - 300, gw: 10 }).v, 8);
  assert.strictEqual(S.modelAt(c, "rh", { v: 90, at: H6 }), null);   // у модели нет — «нет сопоставимого», не 0
});
test("время дорожных станций: местное Таллина (зима +2, лето +3)", () => {
  assert.strictEqual(S.roadTime("02.12.26 08:30"), Date.parse("2026-12-02T06:30:00Z") / 1000);
  assert.strictEqual(S.roadTime("02.07.26 08:30"), Date.parse("2026-07-02T05:30:00Z") / 1000);
});
test("FMI: разбор multipointcoverage, NaN — нет значения", () => {
  const xml = `<target:Location gml:id="obsloc-fmisid-100971-pos"><gml:name codeSpace="http://xml.fmi.fi/namespace/locationcode/name">Helsinki Kaisaniemi</gml:name></target:Location>
<gml:Point gml:id="point-100971" srsName="x" srsDimension="2"><gml:name>Helsinki Kaisaniemi</gml:name><gml:pos>60.17523 24.94459 </gml:pos></gml:Point>
<swe:field name="t2m" xlink:href="x"/><swe:field name="wawa" xlink:href="x"/><swe:field name="rh" xlink:href="x"/>
<gmlcov:positions>
60.17523 24.94459 ${NOW - 1200}
60.17523 24.94459 ${NOW - 600}
</gmlcov:positions>
<gml:doubleOrNilReasonTupleList>
6.5 0.0 95.0
6.8 NaN NaN
</gml:doubleOrNilReasonTupleList>`;
  const l = S.parseFI(xml);
  assert.strictEqual(l.length, 1);
  assert.strictEqual(l[0].name, "Helsinki Kaisaniemi");
  assert.strictEqual(l[0].v.t.v, 6.8);
  assert.strictEqual(l[0].v.rh.v, 95);
  assert.strictEqual(l[0].v.rh.at, NOW - 1200);     // у каждой величины своё время
  assert.strictEqual(l[0].v.wx.code, 0);
});

// ── мониторинг: сверка на искусственных запусках (проверка формул, не результаты) ──
function runs(spec) {
  // spec(i, t) → { om, ee, obsP } для запусков каждые 15 мин
  const out = [], t0 = NOW - 6 * 3600;
  for (let i = 0; i < 20; i++) {
    const t = t0 + i * 900, s = spec(i, t);
    out.push({ v: "v17", run: t, src: { om: "ok" }, c: { x: { src: { ee: { st: "ok", age: 5 }, fi: { st: "off" } },
      om: s.om, ee: s.ee, auto: s.ee, obs: { p: Object.assign({ id: "fi:1", n: "S", d: 2, at: t - 300 }, s.p), t: { id: "fi:1", n: "S", d: 2, v: 1, at: t - 300 } } } } });
  }
  return out;
}
const sumFor = (rs, s) => M.summarize(M.compute(rs, NOW).filter(c => c.s === s));
test("мониторинг: попадание и промах по станции", () => {
  // осадки на станции с 5-го запуска; модель предсказала их с 3-го, радар — нет
  const rs = runs(i => ({ om: { y60: i >= 3, on: i >= 3 ? 30 : undefined, th0: 0, th: [] }, ee: { cov: true, y60: false }, p: { s: i >= 5 ? "yes" : "no" } }));
  const om = sumFor(rs, "om").p, ee = sumFor(rs, "ee").p;
  // запуски 1–2 — промах модели (осадки начались в пределах часа, а она обещала позже)
  assert(om.h > 0 && om.m === 2 && om.f === 0, JSON.stringify(om));
  assert(ee.h === 0 && ee.m === om.h + om.m, JSON.stringify(ee));
});
test("мониторинг: нет данных станции не считается «сухо»", () => {
  const rs = runs(() => ({ om: { y60: true, th0: 0, th: [] }, ee: { cov: true, y60: false }, p: { s: "unknown" } }));
  const p = sumFor(rs, "om").p;
  assert.strictEqual(p.n, 0);
  assert(p.unk > 0);
});
test("мониторинг: метрики не считаются при малой выборке", () => {
  const rs = runs(i => ({ om: { y60: false, th0: 0, th: [] }, ee: { cov: true, y60: false }, p: { s: "no" } }));
  const p = sumFor(rs, "om").p;
  assert.strictEqual(p.pod, undefined);
});
test("мониторинг: ошибка начала — до интервала наблюдения", () => {
  // станция сухо до запуска 8, с 8 — осадки; радар с запуска 4 обещает начало через 40 мин (окно 30–50)
  const rs = runs(i => ({ om: { y60: false, th0: 0, th: [] }, ee: { cov: true, y60: i >= 4 && i < 8, on: i >= 4 && i < 8 ? 40 : undefined, arr: i >= 4 && i < 8 ? { min: 30, max: 50 } : undefined }, p: { s: i >= 8 ? "yes" : "no" } }));
  const z = M.compute(rs, NOW).filter(c => c.s === "ee").reduce((a, c) => (a.on += c.on, a.inW += c.inW, a), { on: 0, inW: 0 });
  assert(z.on >= 3, JSON.stringify(z));
  assert(z.inW >= 1);
});

if (failed) { console.log("\n" + failed + " FAILED"); process.exit(1); }
console.log("\nall ok");
