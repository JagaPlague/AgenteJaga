const CACHE_NAME = 'jaga-pwa-v1';
const ASSETS = [
  './index.html',
  './manifest.json',
  './sw-register.js'
];

self.addEventListener('install', e => {
  e.waitUntil(
    caches.open(CACHE_NAME).then(cache => cache.addAll(ASSETS))
  );
});

self.addEventListener('fetch', e => {
  e.respondWith(
    caches.match(e.request).then(response => response || fetch(e.request))
  );
});
