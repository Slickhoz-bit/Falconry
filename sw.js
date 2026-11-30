const CACHE = "falconry-v36";
const FILES = ["./", "./index.html", "./manifest.webmanifest", "./icon-192.png", "./icon-512.png", "./icon-512-maskable.png", "./apple-touch-icon.png"];
self.addEventListener("install", e => { e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES))); self.skipWaiting(); });
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))));
  self.clients.claim();
});
// Network first (so updates arrive), but fall back to the saved copy after 4 seconds on a slow connection,
// or straight away when offline. The update check (version.json) is never cached.
self.addEventListener("fetch", e => {
  if (e.request.method !== "GET") return;
  const url = new URL(e.request.url);
  if (url.origin !== self.location.origin || url.pathname.endsWith("version.json")) return;
  e.respondWith((async () => {
    const net = fetch(e.request).then(r => {
      if (r.ok && r.type === "basic") { const copy = r.clone(); caches.open(CACHE).then(c => c.put(e.request, copy)); }
      return r;
    });
    try {
      const r = await Promise.race([net, new Promise(res => setTimeout(res, 4000, null))]);
      if (r) return r;
    } catch (err) { /* offline: use the saved copy */ }
    const cached = await caches.match(e.request) || (e.request.mode === "navigate" ? await caches.match("./index.html") : null);
    return cached || net;
  })());
});
