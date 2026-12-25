// موسيقى: keeps the app on the device so it opens without internet (same as ألواني).
// When the app changes, change the name below (museeqa-v3, v4 ...): tablets then fetch every file again.
// Everything the app needs is in these files (the songs, pictures and sounds are inside index.html).
// v2: songs. v3: one-finger song, which song is hiding?, the drum, goodnight notes. v4: the learning journey, the Garden games.
const CACHE = 'museeqa-v4';
const FILES = ['./', './index.html', './manifest.webmanifest', './icon-64.png', './icon-180.png', './icon-192.png', './icon-512.png'];
self.addEventListener('install', e => {
  // 'reload' skips the browser's own short-term copy, so the new cache really holds the new files
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES.map(f => new Request(f, { cache: 'reload' })))).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET' || new URL(req.url).origin !== location.origin) return;
  if (req.mode === 'navigate') {
    // the newest version when online, the saved one when not, and the saved one when the network
    // has not answered within 3 seconds (a hotspot with no signal); the newest is still saved for next time.
    // 'no-cache' asks the server every time (a quick check when nothing changed) instead of reusing
    // the browser's own copy, which GitHub Pages allows for 10 minutes; so an update shows at once.
    let ask = req;
    try { ask = new Request(req, { cache: 'no-cache' }); } catch (err) {}
    const net = fetch(ask).then(res => {
      if (res.type === 'opaqueredirect') return res;
      // the site answering an error (moved, switched off): the saved app, never the server's error page with its links
      if (!res.ok) return caches.match('./index.html').then(hit => hit || res);
      // only the app's own page is saved as the app
      if (!/\/(index\.html)?$/.test(new URL(req.url).pathname)) return res;
      const copy = res.clone();
      return caches.open(CACHE).then(c => c.put('./index.html', copy)).then(() => res);
    });
    const late = new Promise(r => setTimeout(r, 3000)).then(() => caches.match('./index.html')).then(hit => hit || net);
    e.respondWith(Promise.race([net, late]).catch(() => caches.match('./index.html')));
    e.waitUntil(net.catch(() => {}));
    return;
  }
  e.respondWith(caches.match(req, { ignoreSearch: true }).then(hit => hit || fetch(req)));
});
