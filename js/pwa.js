// Offline play, and updates that replace the old saved copy.
if ('serviceWorker' in navigator && location.protocol !== 'file:') {
  const had = !!navigator.serviceWorker.controller; let done = false;
  navigator.serviceWorker.register('sw.js', { updateViaCache: 'none' }).then(r => {
    const look = () => r.update().catch(() => {}); document.addEventListener('visibilitychange', () => { if (!document.hidden) look(); });
  }).catch(() => {});
  // A new version took over: reload once, but never in the middle of a game (progress is saved either way). Someone who is
  // playing gets it when they go back to the list, so an old engine never opens a new room.
  navigator.serviceWorker.addEventListener('controllerchange', () => {
    if (!had || done) return; done = self.tootStale = true; if (document.body.dataset.v === 'title') { try { if (document.body.classList.contains('choosing')) sessionStorage.setItem('toot-list', '1'); } catch { } location.reload(); } document.addEventListener('visibilitychange', () => { if (document.hidden) location.reload(); });
  });
}
