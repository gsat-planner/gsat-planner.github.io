/* 離線快取。改動任何網站檔案後把 VERSION 加 1，使用者下次開啟就會更新。 */
const VERSION = "v1", CACHE = "gsat-planner-" + VERSION;
const FILES = ["./", "words.csv", "manifest.webmanifest", "icon-192.png", "icon-512.png", "apple-touch-icon.png"];
self.addEventListener("install", e => e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES.map(f => new Request(f, { cache: "reload" })))).then(() => self.skipWaiting())));
self.addEventListener("activate", e => e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith("gsat-planner-") && k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())));
self.addEventListener("fetch", e => {
  const req = e.request;
  if (req.method !== "GET" || !req.url.startsWith(self.registration.scope)) return;
  // 網頁：先拿最新版，沒網路才用快取；其他檔案：先用快取
  if (req.mode === "navigate") e.respondWith(fetch(req).catch(() => caches.open(CACHE).then(c => c.match("./"))));
  else e.respondWith(caches.open(CACHE).then(c => c.match(req)).then(hit => hit || fetch(req)));
});
