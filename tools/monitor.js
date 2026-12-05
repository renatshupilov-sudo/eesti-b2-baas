#!/usr/bin/env node
// Мониторинг точности прогнозов (v17). Запускается GitHub Actions раз в 15 минут.
// Запуски бессрочные. Каждый запуск ДОПИСЫВАЕТ одну строку JSON в <dir>/runs/ГГГГ-ММ-ДД.jsonl (UTC) — ранее записанное не меняется:
//   • прогнозы, выданные СЕЙЧАС: Open-Meteo, радар EE, радар FI, AUTO (EE+FI как на сайте);
//   • наблюдения метеостанций (Keskkonnaagentuur, FMI) — независимая проверка (радар не сверяется сам с собой).
// Сверка прогнозов с более поздними наблюдениями — в tools/monitor-stats.js.
// Зависимости (ставит workflow): pngjs@7.0.0, geotiff@2.1.3.
"use strict";
const fs = require("fs"), path = require("path");
const RE = require("../weather/radar-engine.js");
const ST = require("../weather/stations.js");
const { PNG } = require("pngjs");
const GeoTIFF = require("geotiff");
const ALG = require("./algorithms.js");

const CITIES = [
  { k: "narva", n: "Narva", lat: 59.3772, lon: 28.1903 },
  { k: "narva-joesuu", n: "Narva-Jõesuu", lat: 59.4589, lon: 28.0414 },
  { k: "sillamae", n: "Sillamäe", lat: 59.3997, lon: 27.7631 },
  { k: "johvi", n: "Jõhvi", lat: 59.3592, lon: 27.4211 },
  { k: "tallinn", n: "Tallinn", lat: 59.437, lon: 24.7536 },
  { k: "tartu", n: "Tartu", lat: 58.3806, lon: 26.7251 },
  { k: "helsinki", n: "Helsinki", lat: 60.1699, lon: 24.9384 },
];
const EE_GS = "https://ilmgs.envir.ee/geoserver/ilm";
const FI_S3 = "https://fmi-opendata-radar-geotiff.s3.eu-west-1.amazonaws.com";
const FI_SFX = "_finland_cappi_600_dbzh_finrad_qc.tif";
const STALE_MIN = 20, WET15 = 0.05;
const UA = { "User-Agent": "eesti-ilm-monitor (GitHub Actions)" };

// ── те же функции, что на сайте (weather/index.html) ──────────────────────
const EE_IN = (lat, lon) => lat > 55.9 && lat < 61.5 && lon > 17.95 && lon < 29.75 + (lat - 56) * 0.175;
function tm35(lat, lon) {
  const a = 6378137, f = 1 / 298.257222101, k0 = 0.9996, e2 = f * (2 - f), ep2 = e2 / (1 - e2), e4 = e2 * e2, e6 = e4 * e2;
  const p = lat * Math.PI / 180, l = (lon - 27) * Math.PI / 180, sp = Math.sin(p), cp = Math.cos(p), tp = Math.tan(p);
  const n = a / Math.sqrt(1 - e2 * sp * sp), T = tp * tp, C = ep2 * cp * cp, A = l * cp;
  const M = a * ((1 - e2 / 4 - 3 * e4 / 64 - 5 * e6 / 256) * p - (3 * e2 / 8 + 3 * e4 / 32 + 45 * e6 / 1024) * Math.sin(2 * p) +
    (15 * e4 / 256 + 45 * e6 / 1024) * Math.sin(4 * p) - (35 * e6 / 3072) * Math.sin(6 * p));
  return [500000 + k0 * n * (A + (1 - T + C) * A ** 3 / 6 + (5 - 18 * T + T * T + 72 * C - 58 * ep2) * A ** 5 / 120),
    k0 * (M + n * tp * (A * A / 2 + (5 - T + 9 * C + 4 * C * C) * A ** 4 / 24 + (61 - 58 * T + T * T + 600 * C - 330 * ep2) * A ** 6 / 720))];
}
const FI_EXT = [-208000, 6390000, 1072000, 7926000];
const fiIn = (lat, lon) => { const [x, y] = tm35(lat, lon); return x > FI_EXT[0] && x < FI_EXT[2] && y > FI_EXT[1] && y < FI_EXT[3]; };
function gridPts(lat, lon) {
  const N = RE.N, half = N * RE.KM / 2, dLat = half / 111.2, dLon = half / (111.2 * Math.cos(lat * Math.PI / 180)), pts = [];
  for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) pts.push([lat + dLat - (y + 0.5) * 2 * dLat / N, lon - dLon + (x + 0.5) * 2 * dLon / N]);
  return { pts, bbox: [lon - dLon, lat - dLat, lon + dLon, lat + dLat] };
}
const EE_RGB = ["#0099cc", "#005588", "#7dcf46", "#1ba824", "#f5f53f", "#f0bd31", "#ff7d25", "#f20000", "#ff45ff"].map(h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16)));
function eeCls(r, g, b, al) {
  if (al === 0) return 0;
  if (al < 200) return -1;
  let best = 0, bd = 1e9;
  for (let k = 0; k < EE_RGB.length; k++) { const c = EE_RGB[k], d = (c[0] - r) ** 2 + (c[1] - g) ** 2 + (c[2] - b) ** 2; if (d < bd) { bd = d; best = k; } }
  return best + 1;
}
const nearT = (list, t) => { let b = null; for (const f of list) if (Math.abs(f.t - t) <= 150 && (!b || Math.abs(f.t - t) < Math.abs(b.t - t))) b = f; return b; };

// ── сеть: таймаут, 2 повтора ──────────────────────────────────────────────
async function get(url, kind, tries = 3) {
  let err;
  for (let i = 0; i < tries; i++) {
    try {
      const r = await fetch(url, { headers: UA, signal: AbortSignal.timeout(30000) });
      if (!r.ok) throw new Error("HTTP " + r.status + " " + url.slice(0, 80));
      return kind === "json" ? await r.json() : kind === "buf" ? Buffer.from(await r.arrayBuffer()) : await r.text();
    } catch (e) { err = e; await new Promise(ok => setTimeout(ok, 1500 * (i + 1))); }
  }
  throw err;
}

// ── радар Keskkonnaagentuur ───────────────────────────────────────────────
async function eeTimes(layer) {
  const xml = await get(EE_GS + "/" + layer + "/wms?SERVICE=WMS&REQUEST=GetCapabilities&VERSION=1.1.1", "text");
  const m = xml.match(/<Extent[^>]*name="time"[^>]*>([^<]+)<\/Extent>/);
  return m ? m[1].trim().split(",").map(s => s.trim()).filter(Boolean).map(iso => ({ iso, t: Date.parse(iso) / 1000 })) : [];
}
async function eePng(layer, iso, bbox, W, H) {
  const p = new URLSearchParams({ SERVICE: "WMS", VERSION: "1.1.1", REQUEST: "GetMap", LAYERS: "ilm:" + layer, STYLES: "",
    FORMAT: "image/png", TRANSPARENT: "true", SRS: "EPSG:4326", WIDTH: W, HEIGHT: H, TIME: iso, BBOX: bbox.map(v => v.toFixed(4)).join(",") });
  return PNG.sync.read(await get(EE_GS + "/wms?" + p, "buf"));
}
async function eeGrid(iso, lat, lon) {
  const N = RE.N, { pts, bbox } = gridPts(lat, lon), png = await eePng("cmp_cap", iso, bbox, N, N), px = png.data, m = new Int8Array(N * N);
  for (let i = 0; i < m.length; i++) m[i] = EE_IN(pts[i][0], pts[i][1]) ? eeCls(px[i * 4], px[i * 4 + 1], px[i * 4 + 2], px[i * 4 + 3]) : -1;
  return m;
}
// Прогноз радара EE в точках городов: одна картинка на кадр для всех городов (класс ≥ 1 = ≥ 0,1 мм/ч, как на сайте)
async function eeNowcastPoints(fc, cities, now) {
  const B = [21, 57, 30, 61], W = 900, H = 400, out = {};
  for (const f of fc) {
    let png;
    try { png = await eePng("nowcasting", f.iso, B, W, H); } catch (e) { continue; }
    for (const c of cities) {
      if (out[c.k] || !EE_IN(c.lat, c.lon)) continue;
      const x = Math.floor((c.lon - B[0]) / (B[2] - B[0]) * W), y = Math.floor((B[3] - c.lat) / (B[3] - B[1]) * H), i = (y * W + x) * 4;
      const k = eeCls(png.data[i], png.data[i + 1], png.data[i + 2], png.data[i + 3]);
      if (k >= 1) out[c.k] = { startMin: (f.t - now) / 60, cls: k };
    }
  }
  return out;
}

// ── радар FMI (GeoTIFF на S3, читаем только нужные окна) ──────────────────
async function fiKeys(now) {
  const out = [];
  for (const day of RE.fmiDays(now)) {
    const xml = await get(FI_S3 + "/?list-type=2&max-keys=1000&prefix=" + day + "/finrad/", "text");
    for (const m of xml.matchAll(/<Key>([^<]+)<\/Key>/g)) if (m[1].endsWith(FI_SFX)) { const t = RE.fmiKeyTime(m[1]); if (t) out.push({ key: m[1], t }); }
  }
  return out.sort((a, b) => a.t - b.t);
}
const fiImgs = new Map();
function fiImage(key) {
  if (!fiImgs.has(key)) fiImgs.set(key, GeoTIFF.fromUrl(FI_S3 + "/" + key, { allowFullFile: false, cacheSize: 400, headers: UA }).then(tf => tf.getImage()).then(im => {
    const [x0, y1] = im.getOrigin(), [rx, ry] = im.getResolution();
    im.geo = { x0, y1, rx, ry: -ry, w: im.getWidth(), h: im.getHeight() };
    return im;
  }));
  return fiImgs.get(key);
}
async function fiGrid(key, lat, lon) {
  const { pts } = gridPts(lat, lon), im = await fiImage(key), g = im.geo, step = 4;
  const xy = pts.map(([la, lo]) => { const [x, y] = tm35(la, lo); return [(x - g.x0) / g.rx, (g.y1 - y) / g.ry]; });
  let x0 = Infinity, y0 = Infinity, x1 = -Infinity, y1 = -Infinity;
  xy.forEach(([x, y]) => { x0 = Math.min(x0, x); y0 = Math.min(y0, y); x1 = Math.max(x1, x); y1 = Math.max(y1, y); });
  x0 = Math.max(0, Math.floor(x0)); y0 = Math.max(0, Math.floor(y0)); x1 = Math.min(g.w, Math.ceil(x1) + 1); y1 = Math.min(g.h, Math.ceil(y1) + 1);
  const v = new Uint8Array(pts.length).fill(255);
  if (x1 > x0 && y1 > y0) {
    const W = Math.max(1, Math.round((x1 - x0) / step)), H = Math.max(1, Math.round((y1 - y0) / step));
    const r = await im.readRasters({ window: [x0, y0, x1, y1], width: W, height: H, samples: [0], interleave: true, resampleMethod: "nearest" });
    xy.forEach(([x, y], i) => { const px = Math.floor((x - x0) * W / (x1 - x0)), py = Math.floor((y - y0) * H / (y1 - y0)); if (px >= 0 && py >= 0 && px < W && py < H) v[i] = r[py * W + px]; });
  }
  const m = new Int8Array(v.length);
  for (let i = 0; i < v.length; i++) m[i] = RE.fiPixelCls(v[i]);
  return m;
}

// Компактная запись оценки радара: есть ли осадки в ближайшие 60 мин и когда начнутся
function verdict(a, mv) {
  if (!a) return null;
  const o = { cov: a.cov };
  if (!a.cov) return o;
  o.wet = a.wetNow; if (a.wetNow) o.cls = a.nowCls;
  if (a.arr) o.arr = { min: a.arr.min, max: a.arr.max, via: a.arr.via, cls: a.arr.cls, open: a.arr.open || undefined };
  if (a.far != null) o.far = Math.round(a.far);
  if (a.near) o.near = true; if (a.away) o.away = true;
  if (mv) o.mv = { kmh: Math.round(mv.kmh), from: Math.round(mv.from) };
  o.y60 = !!(a.wetNow || (a.arr && a.arr.min <= 60));
  if (a.wetNow) o.on = 0; else if (a.arr) o.on = Math.round((a.arr.min + a.arr.max) / 2);
  return o;
}

async function radarFor(c, now, ee, fi, ncPts) {
  const { pts } = gridPts(c.lat, c.lon), probe = [pts[0], pts[RE.N - 1], pts[pts.length - RE.N], pts[pts.length - 1], [c.lat, c.lon]];
  const src = { ee: { st: "off" }, fi: { st: "off" } }, lists = { ee: ee.past, fi: fi.past };
  if (probe.some(q => EE_IN(q[0], q[1]))) src.ee.st = ee.err ? "err" : ee.past.length ? "ok" : "err";
  if (probe.some(q => fiIn(q[0], q[1]))) src.fi.st = fi.err ? "err" : fi.past.length ? "ok" : "err";
  for (const k of ["ee", "fi"]) if (src[k].st === "ok") {
    src[k].t = lists[k][lists[k].length - 1].t;
    src[k].age = Math.round((now - src[k].t) / 60);
    if (now - src[k].t > STALE_MIN * 60) src[k].st = "stale";
  }
  const load = (k, t) => { const f = nearT(lists[k], t); return !f ? Promise.resolve(null) : k === "ee" ? eeGrid(f.iso, c.lat, c.lon) : fiGrid(f.key, c.lat, c.lon); };
  const grids = {};
  for (const k of ["ee", "fi"]) {
    if (src[k].st !== "ok") continue;
    const t0 = src[k].t;
    const g = await Promise.all([t0, t0 - 1800, t0 - 3600].map(t => load(k, t).catch(e => { console.warn(k, c.k, e.message); return "err"; })));
    if (!g[0] || g[0] === "err") { src[k].st = "err"; continue; }
    grids[k] = { t0, g: g.map(x => (x === "err" ? null : x)) };
  }
  const nc = ncPts[c.k] || null, ncH = ee.fc.length ? Math.round((ee.fc[ee.fc.length - 1].t - now) / 60) : 0;
  const one = k => {
    if (!grids[k]) return null;
    const G = grids[k], mv = G.g[1] ? RE.motionMulti({ [k]: G.g }, 0.5, 0.5) : null;
    const cov = G.g[0][(RE.N / 2) * RE.N + RE.N / 2] >= 0;
    return verdict(RE.analyse(G.g[0], mv, (now - G.t0) / 60, k === "ee" && cov ? nc : null, k === "ee" && cov ? ncH : 0), mv);
  };
  // AUTO — как nowcast() на сайте: общий момент последнего кадра, объединённая сетка
  let auto = null;
  const ok = Object.keys(grids);
  if (ok.length) {
    let t0 = Math.min(...ok.map(k => grids[k].t0)), used = ok.filter(k => nearT(lists[k], t0));
    if (used.length < ok.length) { t0 = Math.max(...ok.map(k => grids[k].t0)); used = ok.filter(k => nearT(lists[k], t0)); }
    const gs = {};
    for (const k of used) gs[k] = grids[k].t0 === t0 ? grids[k].g : await Promise.all([t0, t0 - 1800, t0 - 3600].map(t => load(k, t).catch(() => null)));
    const use = used.filter(k => gs[k][0]);
    if (use.length) {
      const g0 = RE.merge(use.map(k => gs[k][0])), sets = {};
      for (const k of use) if (gs[k][1]) sets[k] = gs[k];
      const mv = RE.motionMulti(sets, 0.5, 0.5);
      const eeCov = use.includes("ee") && grids.ee && grids.ee.g[0][(RE.N / 2) * RE.N + RE.N / 2] >= 0;
      auto = verdict(RE.analyse(g0, mv, (now - t0) / 60, eeCov ? nc : null, eeCov ? ncH : 0), mv);
      if (auto) { auto.used = use; auto.age = Math.round((now - t0) / 60); }
    }
  }
  return { src: { ee: { st: src.ee.st, age: src.ee.age }, fi: { st: src.fi.st, age: src.fi.age } }, ee: one("ee"), fi: one("fi"), auto };
}

// ── Open-Meteo: один запрос на все города ─────────────────────────────────
async function openMeteo() {
  const p = new URLSearchParams({
    latitude: CITIES.map(c => c.lat).join(","), longitude: CITIES.map(c => c.lon).join(","),
    minutely_15: "temperature_2m,precipitation,snowfall", forecast_minutely_15: "12",
    hourly: "temperature_2m,weather_code", forecast_hours: "25", timeformat: "unixtime", timezone: "GMT",
  });
  const j = await get("https://api.open-meteo.com/v1/forecast?" + p, "json");
  return Array.isArray(j) ? j : [j];
}
const SNOW_CODES = new Set([71, 73, 75, 77, 85, 86]), FREEZE_CODES = new Set([56, 57, 66, 67]);
function precipKind(mm, snowCm, code, temp) {   // как на сайте
  if (FREEZE_CODES.has(code)) return "freezing";
  if (SNOW_CODES.has(code) && !(snowCm > 0)) return "snow";
  if (!(mm > 0) && temp != null) return temp <= 0 ? "snow" : temp < 1.5 ? "sleet" : "rain";
  const frac = mm > 0 ? (snowCm || 0) / 0.7 / mm : 0;
  return frac >= 0.8 ? "snow" : frac >= 0.25 ? "sleet" : "rain";
}
function omFor(j, now) {
  const m = j.minutely_15, h = j.hourly;
  // 15-минутные шаги, начиная с текущего (шаг [t, t+15) содержит «сейчас»)
  let i0 = m.time.findIndex(t => t + 900 > now); if (i0 < 0) i0 = 0;
  const hi = Math.max(0, h.time.findIndex(t => t + 3600 > now)), code0 = h.weather_code[hi];
  const p15 = m.precipitation.slice(i0, i0 + 8), s15 = m.snowfall.slice(i0, i0 + 8), tm = m.temperature_2m.slice(i0, i0 + 8);
  const wetK = p15.findIndex(x => x != null && x >= WET15);
  const o = { t15: m.time[i0], p15, th0: h.time[hi], th: h.temperature_2m.slice(hi, hi + 25) };
  // осадки в ближайшие 60 мин (4 шага, первый — текущий) и начало — середина первого «мокрого» шага
  o.y60 = wetK >= 0 && wetK < 4;
  if (wetK >= 0) { o.on = Math.max(0, Math.round((m.time[i0 + wetK] + 450 - now) / 60)); o.kind = precipKind(p15[wetK], s15[wetK], code0, tm[wetK]); }
  if (wetK === 0) { const e = p15.findIndex(x => !(x >= WET15)); o.end = e > 0 ? Math.round((m.time[i0 + e] - now) / 60) : null; }
  return o;
}

// ── наблюдения: температура (станция «Сейчас») и осадки (ближайшая станция с датчиком) ─
function obsFor(c, list, now) {
  const o = {}, p = ST.pick(list, c.lat, c.lon, now);
  if (p.main && p.main.d <= ST.MAX_KM && ST.fresh(p.main.st, "t", now)) o.t = { id: p.main.st.id, n: p.main.st.name, d: +p.main.d.toFixed(1), v: p.main.val.v, at: p.main.val.at };
  for (const s of ST.nearby(list, c.lat, c.lon, now, 30)) {
    if (s.st.src === "road") continue;
    const q = ST.precipObs(s.st, now);
    if (q.state === "unknown") continue;
    o.p = { id: s.st.id, n: s.st.name, d: +s.d.toFixed(1), s: q.state, kind: q.kind, at: q.at, by: q.by };
    const pr = s.st.v.pr1h; if (pr && ST.fresh(s.st, "pr1h", now)) { o.p.pr1h = pr.v; o.p.prAt = pr.at; }
    break;
  }
  // Archive historical samples from the selected stations without changing the live forecast.
  const selected = new Set([o.t && o.t.id, o.p && o.p.id].filter(Boolean));
  o.history = [];
  for (const st of list) {
    if (!selected.has(st.id) || !st.history) continue;
    for (const h of st.history) {
      if (h.at > now) continue;
      const row = { id: st.id, at: h.at };
      if (h.v.t) row.t = h.v.t.v;
      const q = ST.precipObs({ ...st, v: h.v }, h.at);
      if (q.state !== "unknown") { row.p = { id: st.id, at: q.at, s: q.state, kind: q.kind, by: q.by }; }
      if (h.v.pr1h) { row.p = row.p || {id: st.id, at: h.at, s: "unknown"}; row.p.pr1h = h.v.pr1h.v; row.p.prAt = h.v.pr1h.at; }
      if (row.t != null || row.p) o.history.push(row);
    }
  }
  return o;
}

async function main() {
  const dir = process.argv[2] || "monitor-data", now = Math.round(Date.now() / 1000);
  const ver = (fs.readFileSync(path.join(__dirname, "../weather/sw.js"), "utf8").match(/VERSION = "wx-(v\d+)"/) || [])[1] || "?";
  // f — формат записи (2: добавлены a и dur), v — версия сайта, a — версия алгоритма прогноза (tools/algorithms.json)
  const run = { f: 2, v: ver, a: ALG.current().id, run: now, src: {}, c: {} };
  // станции
  let list = [];
  try { list = list.concat(ST.parseEE(await get(ST.EE_URL, "json"))); run.src.eeObs = "ok"; } catch (e) { run.src.eeObs = "err"; console.warn("ee obs", e.message); }
  try { list = list.concat(ST.parseFI(await get(ST.fiUrl(now, [21, 58.5, 30, 61.5]), "text"), true)); run.src.fiObs = "ok"; } catch (e) { run.src.fiObs = "err"; console.warn("fi obs", e.message); }
  // радары: списки кадров
  const ee = { past: [], fc: [], err: false }, fi = { past: [], err: false };
  try {
    const [r, n] = await Promise.all([eeTimes("cmp_cap"), eeTimes("nowcasting").catch(() => [])]);
    ee.past = r.filter(f => f.t > now - 3 * 3600 && f.t <= now + 60);
    const lastR = ee.past.length ? ee.past[ee.past.length - 1].t : 0;
    ee.fc = n.filter(f => f.t > lastR && Math.round((f.t - lastR) / 60) % 10 === 0);
  } catch (e) { ee.err = true; console.warn("ee radar", e.message); }
  try { fi.past = (await fiKeys(now)).filter(f => f.t > now - 3 * 3600); } catch (e) { fi.err = true; console.warn("fi radar", e.message); }
  const ncPts = ee.fc.length ? await eeNowcastPoints(ee.fc, CITIES, now).catch(() => ({})) : {};
  let om = null;
  try { om = await openMeteo(); run.src.om = "ok"; } catch (e) { run.src.om = "err"; console.warn("open-meteo", e.message); }
  for (let i = 0; i < CITIES.length; i++) {
    const c = CITIES[i], r = {};
    try { if (om) r.om = omFor(om[i], now); } catch (e) { console.warn("om", c.k, e.message); }
    try { Object.assign(r, await radarFor(c, now, ee, fi, ncPts)); } catch (e) { console.warn("radar", c.k, e.message); r.src = { ee: { st: "err" }, fi: { st: "err" } }; }
    r.obs = obsFor(c, list, now);
    run.c[c.k] = r;
  }
  const day = new Date(now * 1000).toISOString().slice(0, 10);
  fs.mkdirSync(path.join(dir, "runs"), { recursive: true });
  run.dur = Math.round(Date.now() / 1000) - now; // длительность сбора, с (расход GitHub Actions)
  fs.appendFileSync(path.join(dir, "runs", day + ".jsonl"), JSON.stringify(run) + "\n");
  console.log("run", new Date(now * 1000).toISOString(), JSON.stringify(run.src), Object.entries(run.c).map(([k, r]) =>
    k + ":" + (r.auto ? (r.auto.y60 ? "Y" : "n") : "-") + "/" + (r.om ? (r.om.y60 ? "Y" : "n") : "-") + "/" + (r.obs.p ? r.obs.p.s : "?") + "/" + (r.obs.t ? r.obs.t.v : "?")).join(" "));
}
if (require.main === module) main().catch(e => { console.error(e); process.exit(1); });
module.exports = { CITIES, omFor, verdict, precipKind };
