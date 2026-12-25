// Eski Viscora oyunu bu adrese bir servis calisani kurmustu ve eski sayfayi onbellekten gosteriyordu.
// Bu dosya o onbellegi temizler ve kendini kaldirir. SILME: eski ziyaretciler yeni siteyi goremez.
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil((async () => {
  for (const k of await caches.keys()) if (k.startsWith('viscora-')) await caches.delete(k);
  await self.registration.unregister();
  for (const c of await self.clients.matchAll({ type: 'window' })) c.navigate(c.url);
})()));
