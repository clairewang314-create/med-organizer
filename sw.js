"use strict";
// Offline support for the Medication & Supplement Organizer.
// This cache holds only the page's own static files: the page, the barcode
// reader and the text reader. It never holds inventory, photos or notes.
const CACHE = "med-organizer-v1";
const CORE = [
  "./",
  "./index.html",
  "./barcode/zxing-wasm.js",
  "./barcode/zxing_reader.wasm"
];

self.addEventListener("install", e => {
  e.waitUntil(
    caches.open(CACHE)
      .then(c => Promise.allSettled(CORE.map(u => c.add(new Request(u, { cache: "reload" })))))
      .then(() => self.skipWaiting())
  );
});

self.addEventListener("activate", e => {
  e.waitUntil(
    caches.keys()
      .then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener("fetch", e => {
  const r = e.request;
  if (r.method !== "GET") return;
  const u = new URL(r.url);
  if (u.origin !== location.origin) return;
  if (u.pathname.endsWith("/sw.js")) return;

  if (r.mode === "navigate") {
    // Page: try the network first so updates arrive, then use the saved copy.
    e.respondWith(
      fetch(r)
        .then(res => {
          if (res && res.ok) {
            const cp = res.clone();
            caches.open(CACHE).then(c => c.put(r, cp));
          }
          return res;
        })
        .catch(() => caches.match(r).then(hit => hit || caches.match("./index.html")))
    );
    return;
  }

  // Static files: use the saved copy first, else fetch and save it.
  e.respondWith(
    caches.match(r).then(hit => hit || fetch(r).then(res => {
      if (res && res.ok && res.type === "basic") {
        const cp = res.clone();
        caches.open(CACHE).then(c => c.put(r, cp));
      }
      return res;
    }))
  );
});
