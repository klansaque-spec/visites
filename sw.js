// Service worker: avisos (Firebase Cloud Messaging) + funcionament bàsic sense connexió.
importScripts('./config.js');
const CACHE = 'visites-v15';
const SHELL = ['./', './index.html', './config.js', './manifest.webmanifest', './icons/icon-192.png', './fonts/bricolage-latin.woff2'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(SHELL)).catch(() => {}));
  self.skipWaiting();
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
// Xarxa primer; si no hi ha connexió, la còpia guardada (només fitxers propis).
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || u.origin !== location.origin) return;
  e.respondWith(
    fetch(e.request).then(r => { const cp = r.clone(); caches.open(CACHE).then(c => c.put(e.request, cp)); return r; })
      .catch(() => caches.match(e.request).then(r => r || caches.match('./index.html')))
  );
});

// Avisos: Firebase mostra sola les notificacions amb "notification" quan l'app és tancada.
if (self.FB_CONFIG && self.FB_CONFIG.apiKey) {
  importScripts('https://www.gstatic.com/firebasejs/10.12.2/firebase-app-compat.js',
                'https://www.gstatic.com/firebasejs/10.12.2/firebase-messaging-compat.js');
  firebase.initializeApp(self.FB_CONFIG);
  firebase.messaging();
}

self.addEventListener('notificationclick', e => {
  e.notification.close();
  const target = self.registration.scope;
  e.waitUntil(clients.matchAll({ type: 'window', includeUncontrolled: true }).then(ws => {
    for (const w of ws) if (w.url.startsWith(target) && 'focus' in w) return w.focus();
    return clients.openWindow(target);
  }));
});
