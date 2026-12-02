// Сервис-воркер приложения «Погода».
// Страница: сначала сеть, без сети — сохранённая копия.
// Прогноз и радар: сначала сеть, без сети — последний сохранённый ответ.
// Leaflet с CDN: из кэша. Плитки карт не кэшируем (их слишком много).
const VERSION = "wx-v17";
const SHELL = [
  "./",
  "./index.html",
  "./radar-engine.js?v16",
  "./stations.js?v17",
  "./manifest.webmanifest",
  "./icons/icon-192.png",
  "./icons/icon-512.png",
  "./icons/favicon-32.png",
  "https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.js",
  "https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.css",
];
const DATA_HOSTS = ["api.open-meteo.com", "api.rainviewer.com"];

self.addEventListener("install", e => {
  e.waitUntil(caches.open(VERSION).then(c => c.addAll(SHELL)).then(() => self.skipWaiting()));
});

self.addEventListener("activate", e => {
  e.waitUntil(
    caches.keys()
      .then(keys => Promise.all(keys.filter(k => k !== VERSION).map(k => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

// Ответ из сохранённой копии помечаем заголовками: страница покажет «нет интернета, прогноз от …»
async function stamp(res) {
  const h = new Headers(res.headers);
  h.set("x-wx-saved", String(Date.now()));
  return new Response(await res.blob(), { status: res.status, statusText: res.statusText, headers: h });
}
async function networkFirst(req, data) {
  const cache = await caches.open(VERSION);
  try {
    // страницу всегда сверяем с сервером, минуя HTTP-кэш браузера (GitHub Pages держит копию до 10 минут)
    const res = await fetch(req, data ? undefined : { cache: "no-cache" });
    if (res.ok) cache.put(req, data ? await stamp(res.clone()) : res.clone());
    return res;
  } catch (err) {
    const hit = await cache.match(req, { ignoreSearch: req.mode === "navigate" });
    if (!hit) throw err;
    if (!data) return hit;
    const h = new Headers(hit.headers);
    h.set("x-wx-offline", "1");
    return new Response(await hit.blob(), { status: hit.status, statusText: hit.statusText, headers: h });
  }
}

async function cacheFirst(req) {
  const hit = await caches.match(req);
  if (hit) return hit;
  const res = await fetch(req);
  if (res.ok) (await caches.open(VERSION)).put(req, res.clone());
  return res;
}

self.addEventListener("fetch", e => {
  const req = e.request;
  if (req.method !== "GET") return;
  const url = new URL(req.url);
  if (req.mode === "navigate" || (url.origin === self.location.origin && url.pathname.startsWith(new URL("./", self.location).pathname))) {
    e.respondWith(networkFirst(req));
  } else if (url.hostname === "cdnjs.cloudflare.com" || url.hostname === "cdn.jsdelivr.net") {
    e.respondWith(cacheFirst(req));
  } else if (DATA_HOSTS.includes(url.hostname)) {
    e.respondWith(networkFirst(req, true));
  }
  // всё остальное (плитки карт, геокодер) — напрямую в сеть
});
