// Plays the real game with real pointer events, start to finish, in a phone-sized frame.
// tests/?w=390&h=844            phone size, full run with wrong moves and a mid-game reload
// tests/?stop=<step>            stop after a step and leave the game there (step names are in STEPS)
// tests/?w=1400&h=900           desktop size
// tests/?room=<id>              which room (rooms/<id>.js holds its steps)
export const q = new URLSearchParams(location.search), W = +(q.get('w') || 390), H = +(q.get('h') || 844), stop = q.get('stop'), f = document.getElementById('f'), logEl = document.getElementById('log');
f.style.width = W + 'px'; f.style.height = H + 'px'; const ROOM = q.get('room') || 'hut';
let bad = 0; export const fail = s => { bad++; log('  FAIL  ' + s); };
export const log = s => { logEl.textContent += s + '\n'; }, wait = ms => new Promise(r => setTimeout(r, ms)), ok = (c, s) => { if (!c) bad++; log((c ? '  ok    ' : '  FAIL  ') + s); };
export const G = () => f.contentWindow.__game, D = () => f.contentDocument, S = () => G().S, F = () => S().f;
export const open_ = () => new Promise(r => { f.onload = r; f.src = '../index.html?t=' + Date.now(); });
export const until = async (fn, ms = 15000, what = '') => { const t = performance.now(); while (!fn()) { if (performance.now() - t > ms) throw new Error('timed out: ' + what); await wait(40); } };
export const idle = () => until(() => !G().busy, 20000, 'idle');
export const ev = (t, x, y, el) => { const w = f.contentWindow; (el || D().getElementById('stage')).dispatchEvent(new w.PointerEvent(t, { clientX: x, clientY: y, pointerId: 7, pointerType: 'touch', isPrimary: true, bubbles: true })); };
export async function tapAt(x, y) { ev('pointerdown', x, y); await wait(30); ev('pointerup', x, y); await wait(60); }
export const spot = id => G().HS.find(h => h.id === id), mid = h => { const b = h.c || h.at ? null : h.box; return h.at || h.c || [(b[0] + b[2]) / 2, (b[1] + b[3]) / 2]; };
export async function tap(id, dx = 0, dy = 0) { await idle(); const h = spot(id); if (!h) throw new Error(`no hot spot "${id}" in ${G().view}: ` + G().HS.map(h => h.id)); const c = mid(h), [x, y] = G().toCss(c[0] + dx, c[1] + dy); if (x < 0 || y < 0 || x > W || y > H) { bad++; log(`  FAIL  ${id} is off screen at ${x | 0},${y | 0}`); } await tapAt(x, y); await idle(); }
export async function hold(i) { await idle(); if (G().sel === i) return; const e = D().querySelector(`.slot[data-i="${i}"]`); if (!e) throw new Error('not carrying ' + i + ': ' + S().inv); e.click(); await wait(40); }
export const use = async (i, id) => { await hold(i); await tap(id); };
export const click = async id => { D().getElementById(id).click(); await wait(300); };
export async function home() { await idle(); if (!/^o\d$/.test(G().view)) { D().getElementById('back').click(); await wait(60); await idle(); if (!/^o\d$/.test(G().view)) { D().getElementById('back').click(); await wait(60); await idle(); } } }
export async function goto(zone) { await home(); for (let i = 0; i < 4 && !(spot(zone)); i++) { D().getElementById('right').click(); await wait(60); await idle(); } await tapZone(zone); }
export async function tapZone(zone) { const before = G().view; await tap(zone); await wait(100); await idle(); if (G().view === before) { log('        (centre of ' + zone + ' is covered here, turning)'); D().getElementById('right').click(); await wait(60); await idle(); if (spot(zone)) await tap(zone); await wait(100); await idle(); } }
export async function drag(pts) { const p = pts.map(a => G().toCss(...a)); ev('pointerdown', ...p[0]); for (let i = 1; i < p.length; i++) for (let k = 1; k <= 8; k++) { ev('pointermove', p[i - 1][0] + (p[i][0] - p[i - 1][0]) * k / 8, p[i - 1][1] + (p[i][1] - p[i - 1][1]) * k / 8); await wait(12); } ev('pointerup', ...p.at(-1)); await wait(120); await idle(); }

export const openRoom = async () => { await click('play'); await until(() => D().querySelector(`.room[data-id="${ROOM}"]`), 4000, 'room list'); D().querySelector(`.room[data-id="${ROOM}"]`).click(); await until(() => G().view === 'o0' && !G().busy, 90000, 'room opening'); };
/** Steps every room starts with. */
const START = {
  async title() { ok(D().getElementById('play').offsetHeight >= 44, 'title is up, play button is big enough'); },
  async intro() { await openRoom(); await until(() => D().getElementById('ok'), 5000, 'intro'); await wait(400); },
  async room() { await click('ok'); ok(G().view === 'o0', 'in the room'); await wait(500); },
  async swipe() { const sx = W / 2 + 100; ev('pointerdown', sx, H * .5); for (let d = 0; d <= 200; d += 20) { ev('pointermove', sx - d, H * .5); await wait(16); } ev('pointerup', sx - 200, H * .5); await wait(100); await idle(); ok(G().view === 'o1', 'swipe left turns the room (' + G().view + ')'); for (let i = 0; i < 3; i++) { D().getElementById('right').click(); await wait(60); await idle(); } ok(G().view === 'o0', 'four turns come back round'); },
};
/** And ends with. */
const END = {
  async win() { await until(() => D().getElementById('win').classList.contains('on'), 14000, 'win card'); await wait(900); ok(F().won, `escaped with ${S().toots} toots and ${S().burps || 0} burps`); },
  async list() { await click('pickroom'); ok(/Escaped in/.test(D().querySelector(`.room[data-id="${ROOM}"] small`).textContent), 'the list shows the time'); D().querySelector(`.room[data-id="${ROOM}"]`).click(); await until(() => D().getElementById('ok') && G().view === 'o0', 20000, 'new game'); await wait(400); await click('ok'); ok(!S().inv.length && !Object.keys(F()).length, 'a new game starts clean'); await idle(); },
  async hint() { await click('hint'); await wait(200); ok(D().querySelector('#boxin .now').textContent.length > 10, 'first hint shows'); await click('more'); await click('more'); ok(D().querySelectorAll('#boxin p').length === 3, 'third hint shows'); },
};
/** Close the game and open it again: everything has to still be there. */
export async function reload() { const inv = S().inv.join(), f0 = JSON.stringify(F()); await open_(); await ready(); await click('play'); ok(/Keep going/.test(D().querySelector(`.room[data-id="${ROOM}"] small`).textContent), 'the list says keep going'); D().querySelector(`.room[data-id="${ROOM}"]`).click(); await until(() => G().view === 'o0' && !G().busy, 30000, 'resume'); ok(S().inv.join() === inv && JSON.stringify(F()) === f0, 'same things carried, same progress'); }

export const ready = () => until(() => D() && D().body && D().body.classList.contains('ready'), 90000, 'loading');
(async () => {
  const STEPS = { ...START, ...(await import(`./rooms/${ROOM}.js`)).default, ...END };
  try { if (!q.has('keep')) { localStorage.removeItem('toot-and-trouble-1'); localStorage.removeItem('toot-room-' + ROOM); localStorage.removeItem('toot-best'); }; } catch { }
  log(`${W} x ${H}`); await open_(); f.contentWindow.addEventListener('error', e => { bad++; log('  FAIL  script error: ' + e.message + ' ' + e.lineno); }); f.contentWindow.addEventListener('unhandledrejection', e => { bad++; log('  FAIL  promise: ' + (e.reason && e.reason.message)); });
  const t0 = performance.now(); try { await ready(); log(`loaded in ${((performance.now() - t0) / 1000).toFixed(1)}s`); for (const k in STEPS) { log(k); await STEPS[k](); if (k === stop) { log('STOPPED at ' + k); return; } } } catch (e) { bad++; log('  FAIL  ' + e.message + ' in ' + (G() && G().view)); }
  log(bad ? `DONE: ${bad} problem(s)` : 'DONE: everything passed'); document.title = bad ? 'FAILED' : 'PASSED';
})();
