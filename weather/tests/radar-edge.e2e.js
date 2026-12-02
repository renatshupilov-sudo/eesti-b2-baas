// Пограничные случаи радара на настоящей странице (Playwright):
//   node weather/tests/radar-edge.e2e.js [LIBDIR]
// Радарные данные подменяются (fiKeys / fiGrid / eeGrid), прогноз модели — настоящий.
// LIBDIR (необязательно) — папка с leaflet.js, leaflet.css и geotiff.js, если CDN недоступен.
const { chromium } = require("playwright");
const path = require("path");
const LIB = process.argv[2];
const PAGE = "file://" + path.resolve(__dirname, "../index.html");

const CASES = [
  { name: "аегунуд: оба радара — кадры ~55 мин назад", setup: "stale", expect: { st: "stale", noRadarText: true }, text: /vananenud \((5\d|60) min\)/ },
  { name: "ühendus katkes: оба источника с ошибкой", setup: "err", expect: { st: "err" }, text: /ei õnnestunud laadida/ },
  { name: "üks allikas katkes: FI ошибка, EE работает", setup: "fiErr", expect: { st: "arr", used: ["ee"], fi: "err" }, srcl: /Soome — laadimise tõrge/ },
  { name: "levi puudub: ни один радар не измеряет здесь", setup: "nocov", expect: { st: "nocov" }, text: /radarid ei mõõda/ },
  { name: "vastuolu: EE сухо, FI видит осадки на подходе", setup: "conflict", expect: { st: "arr", used: ["ee", "fi"] }, text: /\d+–\d+ min pärast/ },
  { name: "sajab: оба радара видят осадки над местом", setup: "wet", expect: { st: "wet" }, text: /sajab/ },
  { name: "kuiv: оба радара сухо — без времени прихода", setup: "dry", expect: { st: "dry" } },
];

(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ locale: "et-EE", timezoneId: "Europe/Tallinn" });
  await ctx.addInitScript(() => { localStorage.setItem("wx.lang", "et"); localStorage.setItem("wx.place", JSON.stringify({ name: "Narva", lat: 59.377, lon: 28.19 })); });
  if (LIB) {
    await ctx.route(/leaflet\.min\.js/, r => r.fulfill({ path: LIB + "/leaflet.js", contentType: "application/javascript" }));
    await ctx.route(/leaflet\.min\.css/, r => r.fulfill({ path: LIB + "/leaflet.css", contentType: "text/css" }));
    await ctx.route(/geotiff/, r => r.fulfill({ path: LIB + "/geotiff.js", contentType: "application/javascript" }));
  }
  // настоящие радары не нужны — отвечаем пустотой, чтобы страница не тратила время
  await ctx.route(/fmi-opendata-radar-geotiff|geoserver|ilmateenistus/, r => r.fulfill({ status: 503, body: "" }));
  const p = await ctx.newPage();
  await p.goto(PAGE);
  await p.waitForFunction(() => typeof lastData !== "undefined" && lastData && lastData.hourly, null, { timeout: 60000 });
  let failed = 0;
  for (const c of CASES) {
    const r = await p.evaluate(async setup => {
      const N = RE.N, mid = N / 2, now = Math.floor(Date.now() / 1000 / 300) * 300 - 600;
      const g = v => new Int8Array(N * N).fill(v);
      const blob = (a, cx, cy, w, v) => { for (let y = cy - w; y <= cy + w; y++) for (let x = cx - w; x <= cx + w; x++) a[y * N + x] = v; return a; };
      const age = setup === "stale" ? 2700 : 0;
      const times = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12].map(i => now - age - (12 - i) * 300);
      const ee = times.map(t => ({ t, iso: new Date(t * 1000).toISOString() }));
      // FI: дождевая область идёт с запада 40 км/ч; через 30 мин сдвиг 10 клеток
      const fiAt = t => { const k = Math.round((now - t) / 1800 * 10); const a = g(0); blob(a, mid - 25 - k, mid, 6, 3); blob(a, mid - 35 - k, mid - 12, 4, 2); return a; };
      window.fiKeys = async () => { if (setup === "err" || setup === "fiErr") throw new Error("network"); return times.map(t => ({ t, key: "k" + t })); };
      window.fiGrid = async key => { const t = +key.slice(1); if (setup === "nocov") return g(-1); if (setup === "wet") return blob(g(0), mid, mid, 5, 4); if (setup === "dry") return g(0); return fiAt(t); };
      window.eeGrid = async (layer, iso) => {
        if (setup === "nocov") return g(-1);
        if (setup === "wet") return blob(g(0), mid, mid, 5, 3);
        if (setup === "conflict" || setup === "dry") return g(0);
        return fiAt(Date.parse(iso) / 1000);
      };
      window.eeNowcastPoint = async () => null;
      await nowcast(ee, setup === "err");
      return {
        st: ncState(), used: NC.used, fi: NC.src.fi.st, ee: NC.src.ee.st,
        arr: NC.a && NC.a.arr, mv: NC.mv && { kmh: Math.round(NC.mv.kmh), from: Math.round(NC.mv.from) },
        story: $("storyMain").textContent + " | " + $("storySub").textContent,
        where: $("whereMain").textContent, srcl: $("whereSrc").textContent, radar: radarLine(),
      };
    }, c.setup);
    const errs = [];
    if (r.st !== c.expect.st) errs.push("состояние " + r.st + ", ожидалось " + c.expect.st);
    if (c.expect.used && JSON.stringify(r.used) !== JSON.stringify(c.expect.used)) errs.push("радары " + JSON.stringify(r.used));
    if (c.expect.fi && r.fi !== c.expect.fi) errs.push("fi " + r.fi);
    if (c.text && !c.text.test(r.radar + " " + r.story + " " + r.where)) errs.push("нет текста " + c.text);
    // устаревшие данные не должны попадать в главную фразу
    if (c.expect.noRadarText && /Radari järgi|📡/.test(r.story)) errs.push("устаревший радар в рассказе: " + r.story);
    if (c.srcl && !c.srcl.test(r.srcl)) errs.push("строка источников: " + r.srcl);
    if (r.arr) {
      // один и тот же интервал во всех местах страницы
      const rng = r.arr.min + "–" + r.arr.max;
      for (const [k, v] of [["story", r.story], ["where", r.where]]) if (/\d+–\d+ min pärast/.test(v) && !v.includes(rng)) errs.push(k + " другой интервал: " + v);
      if (r.arr.max - r.arr.min < 10) errs.push("слишком точный интервал " + rng);
    }
    console.log((errs.length ? "FAIL " : "ok   ") + c.name);
    console.log("     " + r.st + " · " + (r.mv ? r.mv.kmh + " km/h " + r.mv.from + "° · " : "") + r.radar);
    if (errs.length) { failed++; console.log("     " + errs.join("; ") + "\n     story: " + r.story + "\n     where: " + r.where + "\n     src: " + r.srcl); }
  }
  await b.close();
  console.log(failed ? failed + " FAILED" : "all passed");
  process.exit(failed ? 1 : 0);
})();
