// Offline play, and updates that replace the old saved copy.
if ('serviceWorker' in navigator && location.protocol !== 'file:') {
  const had = !!navigator.serviceWorker.controller; let done = false;
  navigator.serviceWorker.register('sw.js', { updateViaCache: 'none' }).then(r => {
    const look = () => r.update().catch(() => {}); document.addEventListener('visibilitychange', () => { if (!document.hidden) look(); });
  }).catch(() => {});
  // A new version took over: reload once, but never in the middle of a game (progress is saved either way).
  navigator.serviceWorker.addEventListener('controllerchange', () => {
    if (!had || done) return; done = true; const go = () => { if (document.body.dataset.v === 'title') location.reload(); }; go(); document.addEventListener('visibilitychange', () => { if (document.hidden) location.reload(); });
  });
}
