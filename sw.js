// Dibuat oleh tools/build.py. Menyimpan semua halaman supaya bisa dibuka tanpa internet.
const CACHE = 'buku-soal-45023a2579';
const FILES = ["./", "index.html", "sumber.html", "bab-1.html", "bab-2.html", "bab-3.html", "bab-4.html", "assets/buku.css", "assets/buku.js", "manifest.webmanifest", "ikon/apple-touch-icon.png", "ikon/favicon.png", "ikon/ikon-192.png", "ikon/ikon-512.png", "ikon/ikon-maskable-512.png"];
const FONT = 'buku-soal-font';

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES)).then(() => self.skipWaiting()));
});

self.addEventListener('activate', e => {
  e.waitUntil(caches.keys()
    .then(keys => Promise.all(keys.filter(k => k !== CACHE && k !== FONT).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.hostname === 'fonts.googleapis.com' || url.hostname === 'fonts.gstatic.com') {
    e.respondWith(caches.open(FONT).then(async c => {
      const hit = await c.match(req);
      const net = fetch(req).then(r => { c.put(req, r.clone()); return r; }).catch(() => hit);
      return hit || net;
    }));
    return;
  }
  if (url.origin !== location.origin) return;
  // Halaman, gaya, dan skrip: ambil versi terbaru dulu kalau ada internet; kalau tidak, pakai simpanan.
  const segar = req.mode === 'navigate' || /\.(html|css|js|webmanifest)$/.test(url.pathname) || url.pathname.endsWith('/');
  if (segar) {
    e.respondWith(fetch(req, { cache: 'no-cache' }).then(r => {
      if (r.ok) { const c = r.clone(); caches.open(CACHE).then(k => k.put(req, c)); }
      return r;
    }).catch(() => caches.match(req, { ignoreSearch: true }).then(hit => hit || caches.match('index.html'))));
    return;
  }
  e.respondWith(caches.match(req, { ignoreSearch: true }).then(hit => hit || fetch(req)));
});
