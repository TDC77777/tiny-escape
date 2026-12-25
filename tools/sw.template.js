// Made by tools/stamp.mjs. Do not edit sw.js by hand.
const VERSION = '__VERSION__', CACHE = 'toot-' + VERSION;
const FILES = __FILES__;                              // [file, fingerprint], the first room's files first
self.addEventListener('install', e => e.waitUntil((async () => {
  const c = await caches.open(CACHE), q = FILES.slice(), before = new Map();
  // Files that have not changed since the last version are copied, not downloaded again.
  for (const k of await caches.keys()) if (k.startsWith('toot-') && k !== CACHE) { const o = await caches.open(k), l = await o.match('./files.json'); if (l) for (const [f, h] of await l.json()) before.set(f + h, o); }
  await Promise.all(Array.from({ length: 4 }, async () => {
    while (q.length) {
      const [f, h] = q.shift(); if (await c.match(f)) continue; const o = before.get(f + h), had = o && await o.match(f); if (had) { await c.put(f, had); continue; }
      const r = await fetch(new Request(f, { cache: 'reload' })); if (!r.ok) throw new Error(f + ' ' + r.status); await c.put(f, r);
    }
  }));
  await c.put('./files.json', new Response(JSON.stringify(FILES))); await self.skipWaiting();
})()));
self.addEventListener('activate', e => e.waitUntil((async () => { for (const k of await caches.keys()) if (k.startsWith('toot-') && k !== CACHE) await caches.delete(k); await self.clients.claim(); })()));
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url); if (e.request.method !== 'GET' || u.origin !== location.origin || !u.href.startsWith(self.registration.scope)) return;
  e.respondWith((async () => {
    const c = await caches.open(CACHE), hit = await c.match(e.request, { ignoreSearch: true }); if (hit) return hit;
    try { return await fetch(e.request); } catch (err) { if (e.request.mode === 'navigate') { const home = await c.match('./'); if (home) return home; } throw err; }
  })());
});
