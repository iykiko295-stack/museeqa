// موسيقى: keeps the app on the device so it opens without internet (same as ألواني).
// After changing a file other than index.html, change the name below (museeqa-v2, v3 ...) so tablets fetch it again.
const CACHE = 'museeqa-v1';
const FILES = ['./', './index.html', './manifest.webmanifest', './icon-64.png', './icon-180.png', './icon-192.png', './icon-512.png'];
self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET' || new URL(req.url).origin !== location.origin) return;
  if (req.mode === 'navigate') {
    // the newest version when online, the saved one when not, and the saved one when the network
    // has not answered within 3 seconds (a hotspot with no signal); the newest is still saved for next time
    const net = fetch(req).then(res => {
      if (!res.ok) return res;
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
