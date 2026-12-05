// Наземные метеостанции для «Погоды»: Keskkonnaagentuur (Эстония), FMI (Финляндия), дорожные станции Transpordiamet.
// Чистые функции без сети (адреса запросов + разбор ответов + выбор станции + проверка осадков).
// Один и тот же файл используют сайт, мониторинг точности (GitHub Actions, Node) и тесты.
//
// Нормализованная станция:
//   { id: "ee:55", src: "ee" | "fi" | "road", name, lat, lon, kind, f: 1.0, v: { t: { v, at }, rh: …, … } }
//   v — только измеренные значения (отсутствующее значение просто не записывается: «нет данных» ≠ 0).
//   at — время измерения, unix-секунды UTC (у каждого значения своё).
// Ключи значений: t — воздух 2 м, °C; rh — %; p — давление на уровне моря, гПа; ws — ветер (10 мин), м/с; wd — откуда, °;
//   wg — порыв, м/с (gw: окно порыва в минутах: 60 у EE, 10 у FMI); pr1h — осадки за час, мм; ri — интенсивность, мм/ч (FMI);
//   wx — явление погоды { code (FMI wawa) | en/et/ru (EE) }; vis — видимость, м; snow — снег, см; td — точка росы, °C
//   (tdCalc: true — рассчитана по t и rh, станция её не передаёт); road — поверхность дороги, °C (только дорожные станции).
(function (root) {
  "use strict";

  // ── Источники ──────────────────────────────────────────────────────────
  // Keskkonnaagentuur: слой «hetkeilm» их geoserver (тот же сервер, что радар; разрешено чтение из браузера — CORS *).
  // paring 999/1023 — основные наборы станций, 11 — синоптические станции (часто ещё с прошлым часом); наборы пересекаются.
  const EE_FIELDS = "ID,Jaam,Ametlik_nimi,tyyp,Time,tains,tains_aeg,wd10ma,ws10ma,ws1hx,ws10ma_aeg,nahtusEst,nahtusEng,nahtusRus,pr1hs,pr1hs_aeg,qffins,rhins,vis1ma,shape,paring";
  const EE_URL = "https://ilmgs.envir.ee/geoserver/ilm/ows?service=WFS&version=2.0.0&request=GetFeature&typeNames=ilm:hetkeilm" +
    "&outputFormat=application/json&CQL_FILTER=" + encodeURIComponent("paring IN (999,1023,11)") + "&propertyName=" + EE_FIELDS;
  // FMI: открытые данные WFS (CORS *), 10-минутные наблюдения. Ограничение FMI: 20 000 запросов в сутки на адрес.
  const FI_PARAMS = ["t2m", "ws_10min", "wg_10min", "wd_10min", "rh", "td", "r_1h", "ri_10min", "snow_aws", "p_sea", "vis", "wawa"];
  const FI_BOX = [19.0, 59.4, 31.6, 70.2];   // вся Финляндия (для карты); для одного места — окно ±1°
  function fiUrl(nowS, box) {
    const b = box || FI_BOX, start = new Date((Math.floor(nowS / 600) * 600 - 70 * 60) * 1000).toISOString().replace(/\.\d+Z$/, "Z");
    return "https://opendata.fmi.fi/wfs?service=WFS&version=2.0.0&request=getFeature&storedquery_id=fmi::observations::weather::multipointcoverage" +
      "&bbox=" + b.map(v => v.toFixed(2)).join(",") + "&parameters=" + FI_PARAMS.join(",") + "&timestep=10&starttime=" + start;
  }
  const fiBoxAround = (lat, lon) => [lon - 1.8, lat - 0.9, lon + 1.8, lat + 0.9];
  // Финские станции могут оказаться ближе эстонских только на севере (побережье Финского залива и выше)
  const fiRelevant = (lat, lon) => lat > 59.3 && lon > 19 && lon < 31.6;

  // ── Пороги ─────────────────────────────────────────────────────────────
  // Свежесть: EE публикует раз в час (значения за :00 появляются через 40–65 мин), FMI — каждые 10 минут.
  const FRESH_MIN = { ee: 100, fi: 40, road: 60 };
  const NEAR_KM = 15;      // дальше — предупреждение «станция далеко»
  const MAX_KM = 30;       // дальше — для «Сейчас» станцию автоматически не берём (берём модель)
  const LIST_KM = 60;      // в ручном выборе — станции до 60 км

  // ── Разбор ─────────────────────────────────────────────────────────────
  const num = v => {
    if (v == null || v === "") return null;
    const n = typeof v === "number" ? v : parseFloat(String(v).replace(",", "."));
    return Number.isFinite(n) ? n : null;
  };
  // «2026-12-02 05:00:09» (UTC) или «2026-12-02T05:00:00Z» → unix-секунды
  const eeTime = s => { if (!s) return null; const t = Date.parse(String(s).trim().replace(" ", "T") + (/[zZ]|[+-]\d\d:?\d\d$/.test(s) ? "" : "Z")); return Number.isFinite(t) ? t / 1000 : null; };
  const inEstonia = (lat, lon) => lat > 57.3 && lat < 60.1 && lon > 21.3 && lon < 28.6;

  // Поправка «представительности» к расстоянию: прибрежная/речная станция хуже описывает погоду в городе, чем метеостанция.
  // (Высоты станций Keskkonnaagentuur не публикует; Эстония равнинная — по высоте не поправляем.)
  const EE_KIND = { MJ: 1, AJ: 1, SJ: 1, JJ: 1, SMJ: 1.1, HJ: 1.15, RJ: 1.25, raba: 1.3 };

  function parseEE(json) {
    // Одна станция приходит в нескольких наборах (paring). Сразу после смены часа новый час публикуется постепенно:
    // в наборах 999/1023 значения пустые, а прошлый час ещё лежит в наборе 11. Поэтому для каждой величины берём
    // самое свежее непустое значение из всех строк станции — со своим временем измерения.
    const by = new Map();
    for (const ft of (json && json.features) || []) {
      const p = ft.properties || {}, c = ft.geometry && ft.geometry.coordinates;
      if (!c || !(c[1] > 50 && c[1] < 62 && c[0] > 15 && c[0] < 35)) continue; // в наборе бывают строки без координат
      if (!by.has(p.ID)) by.set(p.ID, { id: p.ID, name: String(p.Jaam || p.Ametlik_nimi || p.ID).trim(), off: String(p.Ametlik_nimi || "").trim(), kind: p.tyyp, lat: c[1], lon: c[0], rows: [] });
      by.get(p.ID).rows.push(p);
    }
    const out = [];
    for (const r of by.values()) {
      const v = {};
      const put = (k, val, at, extra) => {
        const n = num(val);
        if (n == null || !at) return;
        if (!v[k] || at > v[k].at) v[k] = Object.assign({ v: n, at }, extra || {});
      };
      for (const p of r.rows) {
        const base = eeTime(p.Time), wt = eeTime(p.ws10ma_aeg) || base;
        put("t", p.tains, eeTime(p.tains_aeg) || base);
        put("ws", p.ws10ma, wt); put("wd", p.wd10ma, wt); put("wg", p.ws1hx, wt, { gw: 60 });
        put("pr1h", p.pr1hs, eeTime(p.pr1hs_aeg) || base);
        put("p", p.qffins, base); put("rh", p.rhins, base); put("vis", p.vis1ma, base);
        if ((p.nahtusEng || p.nahtusEst) && base && (!v.wx || base > v.wx.at)) v.wx = { en: p.nahtusEng || "", et: p.nahtusEst || "", ru: p.nahtusRus || "", at: base };
      }
      // ветер: скорость и направление — из одного измерения
      if (v.wd && v.ws && v.wd.at !== v.ws.at) delete v.wd;
      addDew(v);
      out.push({ id: "ee:" + r.id, src: "ee", name: r.name, off: r.off, kind: r.kind, lat: r.lat, lon: r.lon, f: EE_KIND[r.kind] || 1.2, v });
    }
    return out;
  }

  // Точка росы по Магнусу — только если станция её не передаёт; помечаем как расчётную
  function addDew(v) {
    if (v.td || !v.t || !v.rh || !(v.rh.v > 0) || Math.abs(v.t.at - v.rh.at) > 600) return;
    const a = 17.62, b = 243.12, g = Math.log(v.rh.v / 100) + a * v.t.v / (b + v.t.v);
    v.td = { v: Math.round(b * g / (a - g) * 10) / 10, at: v.t.at, calc: true };
  }

  // FMI multipointcoverage: позиции «lat lon время» и строки значений в порядке параметров
  function parseFI(xml, withHistory = false) {
    const s = String(xml || "");
    const names = new Map();               // «lat lon» → { id, name }
    for (const m of s.matchAll(/<target:Location gml:id="obsloc-fmisid-(\d+)-pos">([\s\S]*?)<\/target:Location>/g)) {
      const nm = /locationcode\/name">([^<]*)</.exec(m[2]);
      names.set(m[1], { id: m[1], name: nm ? nm[1] : m[1] });
    }
    const pts = new Map();                 // «lat lon» → fmisid
    for (const m of s.matchAll(/<gml:Point gml:id="point-(\d+)"[^>]*>\s*<gml:name>[^<]*<\/gml:name>\s*<gml:pos>([^<]+)<\/gml:pos>/g)) {
      const [la, lo] = m[2].trim().split(/\s+/).map(Number);
      pts.set(la.toFixed(5) + " " + lo.toFixed(5), m[1]);
    }
    const fields = [...s.matchAll(/<swe:field name="([^"]+)"/g)].map(m => m[1]);
    const pos = /<gmlcov:positions>([\s\S]*?)<\/gmlcov:positions>/.exec(s), val = /<gml:doubleOrNilReasonTupleList>([\s\S]*?)<\/gml:doubleOrNilReasonTupleList>/.exec(s);
    if (!pos || !val || !fields.length) return [];
    const P = pos[1].trim().split(/\n/).map(l => l.trim().split(/\s+/).map(Number));
    const V = val[1].trim().split(/\n/).map(l => l.trim().split(/\s+/).map(x => (x === "NaN" ? null : Number(x))));
    const by = new Map(), history = new Map();
    for (let i = 0; i < P.length && i < V.length; i++) {
      const [la, lo, t] = P[i], key = la.toFixed(5) + " " + lo.toFixed(5);
      let st = by.get(key);
      if (!st) { const id = pts.get(key), nm = id && names.get(id); st = { id: "fi:" + (id || key), src: "fi", name: nm ? nm.name : key, kind: "", lat: la, lon: lo, raw: {} }; by.set(key, st); }
      if (withHistory) {
        if (!history.has(key)) history.set(key, new Map());
        const h = history.get(key), v = h.get(t) || {};
        fields.forEach((f, k) => { const x = V[i][k]; if (!Number.isFinite(x)) return; if (f === 't2m') v.t = { v: x, at: t }; if (f === 'wawa') v.wx = { code: Math.round(x), at: t }; if (f === 'ri_10min' && x >= 0) v.ri = { v: x, at: t }; if (f === 'r_1h' && x >= 0) v.pr1h = { v: x, at: t }; });
        h.set(t, v);
      }
      fields.forEach((f, k) => { const x = V[i][k]; if (x != null && Number.isFinite(x) && (!st.raw[f] || st.raw[f].at <= t)) st.raw[f] = { v: x, at: t }; });
    }
    const MAP = { t2m: "t", ws_10min: "ws", wd_10min: "wd", rh: "rh", td: "td", r_1h: "pr1h", ri_10min: "ri", snow_aws: "snow", p_sea: "p", vis: "vis" };
    const out = [];
    for (const st of by.values()) {
      const v = {};
      for (const [f, k] of Object.entries(MAP)) if (st.raw[f]) v[k] = { ...st.raw[f] };
      if (st.raw.wg_10min) v.wg = { ...st.raw.wg_10min, gw: 10 };
      if (v.snow && v.snow.v < 0) delete v.snow;   // −1 у FMI = «нет снега»? нет: отрицательное — ошибка датчика, не показываем
      if (st.raw.wawa) v.wx = { code: Math.round(st.raw.wawa.v), at: st.raw.wawa.at };
      addDew(v);
      const n = st.name.toLowerCase();
      const f = /majakka|luoto|bogskär|utö|märket|kallbådan|rankki|rönnskär|harmaja|isosaari|tiiriniemi/.test(n) ? 1.5 : /satama|saari|sataman/.test(n) ? 1.25 : 1;
      out.push({ id: st.id, src: "fi", name: st.name, kind: "", lat: st.lat, lon: st.lon, f, v, ...(withHistory ? { history: [...(history.get(st.lat.toFixed(5) + ' ' + st.lon.toFixed(5)) || new Map())].sort((a,b) => a[0]-b[0]).map(([at,v]) => ({at,v})) } : {}) });
    }
    return out;
  }

  // Дорожные станции (roads.json): время «02.12.26 06:30» — местное время Эстонии
  function roadTime(s) {
    const m = /^(\d\d)\.(\d\d)\.(\d\d) (\d\d):(\d\d)/.exec(s || "");
    if (!m) return null;
    const guess = Date.UTC(2000 + +m[3], +m[2] - 1, +m[1], +m[4], +m[5]) / 1000;
    // смещение Europe/Tallinn на этот момент (+2 зимой, +3 летом)
    const off = tzOffsetMin("Europe/Tallinn", guess) * 60;
    return guess - off;
  }
  function tzOffsetMin(tz, s) {
    try {
      const p = new Intl.DateTimeFormat("en-US", { timeZone: tz, hourCycle: "h23", year: "numeric", month: "2-digit", day: "2-digit", hour: "2-digit", minute: "2-digit" })
        .formatToParts(new Date(s * 1000)).reduce((o, x) => (o[x.type] = x.value, o), {});
      return Math.round((Date.UTC(+p.year, +p.month - 1, +p.day, +p.hour % 24, +p.minute) / 1000 - Math.floor(s / 60) * 60) / 60);
    } catch (e) { return 120; }
  }
  function parseRoads(json) {
    return ((json && json.stations) || []).filter(s => s.lat && s.lon).map(s => {
      const at = roadTime(s.time), v = {};
      if (s.air != null && at) v.t = { v: s.air, at };
      if (s.road != null && at) v.road = { v: s.road, at };
      return { id: "road:" + s.id, src: "road", name: s.name, kind: "road", lat: s.lat, lon: s.lon, f: 1.3, v,
        status: s.status || null, ptype: s.ptype || null, warn: s.warn || null, camera: !!s.camera };
    });
  }

  // ── Выбор станции ──────────────────────────────────────────────────────
  function distKm(lat1, lon1, lat2, lon2) {
    const r = Math.PI / 180, a = Math.sin((lat2 - lat1) * r / 2) ** 2 + Math.cos(lat1 * r) * Math.cos(lat2 * r) * Math.sin((lon2 - lon1) * r / 2) ** 2;
    return 6371 * 2 * Math.asin(Math.sqrt(a));
  }
  const ageMin = (x, nowS) => (x && x.at ? (nowS - x.at) / 60 : Infinity);
  const fresh = (st, k, nowS) => { const x = st.v[k]; return !!x && ageMin(x, nowS) <= FRESH_MIN[st.src] && ageMin(x, nowS) >= -15; };

  // Станции рядом: расстояние, «эффективное» расстояние (с поправкой на тип), что есть и насколько свежее
  function nearby(list, lat, lon, nowS, maxKm) {
    return (list || []).map(s => {
      const d = distKm(lat, lon, s.lat, s.lon);
      return { st: s, d, eff: d * (s.f || 1), age: Math.min(...Object.values(s.v).map(x => ageMin(x, nowS))) };
    }).filter(x => x.d <= (maxKm || LIST_KM)).sort((a, b) => a.eff - b.eff);
  }

  // Лучшая станция для величины k: свежее значение, ≤ MAX_KM, минимальное эффективное расстояние.
  // Дорожные станции для воздуха не используем (датчик у полотна дороги), только для температуры дороги.
  function best(list, lat, lon, nowS, k, opt) {
    opt = opt || {};
    const cand = nearby(list, lat, lon, nowS, opt.maxKm || MAX_KM)
      .filter(x => (k === "road" ? x.st.src === "road" : x.st.src !== "road") && fresh(x.st, k, nowS));
    const b = cand[0];
    if (!b) return null;
    return { st: b.st, d: b.d, far: b.d > NEAR_KM, val: b.st.v[k], age: ageMin(b.st.v[k], nowS) };
  }

  // Главная станция места: по температуре воздуха (ручной выбор — если станция есть и её данные свежие).
  // Остальные величины — с той же станции; если её датчик эту величину не меряет — с ближайшей подходящей, но тогда
  // в результате указано, с какой станции (не смешиваем незаметно).
  const KEYS = ["t", "rh", "td", "p", "ws", "wd", "wg", "pr1h", "ri", "wx", "vis", "snow"];
  function pick(list, lat, lon, nowS, manualId) {
    let main = null, manual = false;
    if (manualId) {
      const m = (list || []).find(s => s.id === manualId);
      if (m) {
        const d = distKm(lat, lon, m.lat, m.lon);
        main = { st: m, d, far: d > NEAR_KM, val: m.v.t, age: ageMin(m.v.t, nowS), manual: true };
        manual = true;
        if (!fresh(m, "t", nowS)) main.stale = true;
      }
    }
    if (!main) main = best(list, lat, lon, nowS, "t");
    const by = {};
    for (const k of KEYS) {
      if (main && !main.stale && fresh(main.st, k, nowS)) { by[k] = { st: main.st, d: main.d, val: main.st.v[k], same: true }; continue; }
      if (manual) continue;   // ручной выбор: другие станции не подмешиваем
      const b = best(list, lat, lon, nowS, k);
      if (b) by[k] = { st: b.st, d: b.d, val: b.val, same: !!main && b.st.id === main.st.id, far: b.far };
    }
    return { main, by, manual };
  }

  // ── Осадки по станции ──────────────────────────────────────────────────
  // Явление EE (англ. текст) → вид осадков. «Метель/позёмка» (blowing/drifting snow) — не осадки.
  function eeWxKind(en) {
    const s = String(en || "").toLowerCase();
    if (!s) return null;
    if (/blowing|drifting/.test(s)) return "none";
    if (/glaze|freezing/.test(s)) return "freezing";
    if (/sleet/.test(s)) return "sleet";
    if (/snow/.test(s)) return "snow";
    if (/hail|ice pellet/.test(s)) return "hail";
    if (/drizzle/.test(s)) return "drizzle";
    if (/rain|shower|precip/.test(s)) return "rain";
    return "none";
  }
  // Код текущей погоды FMI (WMO 4680, wawa) → вид осадков; 20–25 — «были в последний час, сейчас нет»
  function wawaKind(c) {
    if (c == null) return null;
    if (c >= 20 && c <= 25) return "recent";
    if (c >= 40 && c <= 49) return "precip";
    if (c >= 50 && c <= 53) return "drizzle";
    if (c >= 54 && c <= 56) return "freezing";
    if (c >= 57 && c <= 63) return "rain";
    if (c >= 64 && c <= 66) return "freezing";
    if (c >= 67 && c <= 68) return "sleet";
    if (c >= 70 && c <= 78) return "snow";
    if (c >= 80 && c <= 84) return "rain";
    if (c >= 85 && c <= 87) return "snow";
    if (c >= 89 && c <= 99) return "rain";
    return "none";
  }
  // Идут ли осадки у станции сейчас: { state: "yes" | "no" | "recent" | "unknown", kind, at, by }
  // «unknown» — у станции нет нужного датчика или данные устарели (это НЕ «сухо»).
  function precipObs(st, nowS) {
    if (!st) return { state: "unknown" };
    const v = st.v, ok = k => fresh(st, k, nowS);
    if (st.src === "fi") {
      const k = ok("wx") ? wawaKind(v.wx.code) : null;
      if (ok("ri") && v.ri.v > 0) return { state: "yes", kind: k && k !== "none" && k !== "recent" ? k : "precip", at: v.ri.at, by: "ri", mmh: v.ri.v };
      if (k && k !== "none" && k !== "recent") return { state: "yes", kind: k, at: v.wx.at, by: "wx" };
      if (k === "recent") return { state: "recent", at: v.wx.at, by: "wx" };
      if (k === "none" || (ok("ri") && v.ri.v === 0)) return { state: "no", at: (v.wx || v.ri).at, by: k ? "wx" : "ri" };
      return { state: "unknown" };
    }
    if (st.src === "ee") {
      const k = ok("wx") ? eeWxKind(v.wx.en) : null;
      if (k && k !== "none") return { state: "yes", kind: k, at: v.wx.at, by: "wx" };
      const pr = ok("pr1h") ? v.pr1h : null;
      if (pr && pr.v > 0) return { state: "recent", at: pr.at, by: "pr1h", mm: pr.v };
      if (k === "none") return { state: "no", at: v.wx.at, by: "wx" };
      if (pr) return { state: "no", at: pr.at, by: "pr1h" };
      return { state: "unknown" };
    }
    return { state: "unknown" };
  }

  // ── Модель в момент наблюдения (для сравнения) ─────────────────────────
  // Сравниваем только сопоставимое: та же величина, те же единицы, тот же интервал осреднения/накопления.
  //   hourly Open-Meteo: мгновенные t/rh/td/p/ветер на час; осадки и порыв — за предыдущий час.
  //   minutely_15: t и порыв за 15 минут.
  // Возвращает { v, at, how } или null (нет сопоставимого значения).
  const MODEL_KEY = { t: "temperature_2m", rh: "relative_humidity_2m", td: "dew_point_2m", p: "pressure_msl", ws: "wind_speed_10m",
    wd: "wind_direction_10m", wg: "wind_gusts_10m", pr1h: "precipitation", vis: "visibility", snow: "snow_depth" };
  function modelAt(c, k, obs) {
    if (!c || !obs || !MODEL_KEY[k]) return null;
    const name = MODEL_KEY[k], at = obs.at, h = c.hourly, m = c.minutely_15;
    const conv = x => (x == null ? null : k === "snow" ? Math.round(x * 1000) / 10 : x);   // снег: м → см
    if (h && h[name]) {
      let j = -1;
      for (let i = 0; i < h.time.length; i++) if (Math.abs(h.time[i] - at) <= 5 * 60) { j = i; break; }
      // порыв: у EE — максимум за час (как hourly), у FMI — за 10 минут (с hourly несопоставимо)
      if (j >= 0 && !(k === "wg" && obs.gw !== 60)) return h[name][j] == null ? null : { v: conv(h[name][j]), at: h.time[j], how: "h" };
    }
    if (m && m[name] && (k === "t" || (k === "wg" && obs.gw === 10))) {
      let j = -1;
      for (let i = 0; i < m.time.length; i++) if (Math.abs(m.time[i] - at) <= 5 * 60) { j = i; break; }
      if (j >= 0 && m[name][j] != null) return { v: m[name][j], at: m.time[j], how: "15" };
    }
    return null;
  }
  // Разница направлений ветра (−180…180)
  const angDiff = (a, b) => ((a - b + 540) % 360) - 180;

  // Радар в точке станции: сетка 2 × 2 км вокруг места (центр — место, строки с севера на юг)
  function gridAt(g, N, KM, lat0, lon0, lat, lon) {
    if (!g) return null;
    const dy = (lat - lat0) * 111.2, dx = (lon - lon0) * 111.2 * Math.cos(lat0 * Math.PI / 180);
    const x = Math.floor(N / 2 + dx / KM), y = Math.floor(N / 2 - dy / KM);
    if (x < 0 || y < 0 || x >= N || y >= N) return null;
    // 3 × 3 клетки вокруг: идёт, если хотя бы в одной есть осадки; −1 везде — радар здесь не измеряет
    let mx = -1;
    for (let j = -1; j <= 1; j++) for (let i = -1; i <= 1; i++) { const xx = x + i, yy = y + j; if (xx >= 0 && yy >= 0 && xx < N && yy < N) mx = Math.max(mx, g[yy * N + xx]); }
    return mx;
  }

  const api = { EE_URL, FI_PARAMS, FI_BOX, FRESH_MIN, NEAR_KM, MAX_KM, LIST_KM, fiUrl, fiBoxAround, fiRelevant, inEstonia,
    parseEE, parseFI, parseRoads, roadTime, tzOffsetMin, distKm, ageMin, fresh, nearby, best, pick, eeWxKind, wawaKind, precipObs,
    modelAt, MODEL_KEY, angDiff, gridAt, num, eeTime };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  root.Stations = api;
})(typeof globalThis !== "undefined" ? globalThis : this);
