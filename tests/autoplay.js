// Plays the real game with real pointer events, start to finish, in a phone-sized frame.
// tests/?w=390&h=844            phone size, full run with wrong moves and a mid-game reload
// tests/?stop=<step>            stop after a step and leave the game there (step names are in STEPS)
// tests/?w=1400&h=900           desktop size
const q = new URLSearchParams(location.search), W = +(q.get('w') || 390), H = +(q.get('h') || 844), stop = q.get('stop'), f = document.getElementById('f'), logEl = document.getElementById('log');
f.style.width = W + 'px'; f.style.height = H + 'px'; const KEY = 'toot-and-trouble-1';
let bad = 0; const log = s => { logEl.textContent += s + '\n'; }, wait = ms => new Promise(r => setTimeout(r, ms)), ok = (c, s) => { if (!c) bad++; log((c ? '  ok    ' : '  FAIL  ') + s); };
const G = () => f.contentWindow.__game, D = () => f.contentDocument, S = () => G().S, F = () => S().f;
const open_ = () => new Promise(r => { f.onload = r; f.src = '../index.html?t=' + Date.now(); });
const until = async (fn, ms = 15000, what = '') => { const t = performance.now(); while (!fn()) { if (performance.now() - t > ms) throw new Error('timed out: ' + what); await wait(40); } };
const idle = () => until(() => !G().busy, 20000, 'idle');
const ev = (t, x, y, el) => { const w = f.contentWindow; (el || D().getElementById('stage')).dispatchEvent(new w.PointerEvent(t, { clientX: x, clientY: y, pointerId: 7, pointerType: 'touch', isPrimary: true, bubbles: true })); };
async function tapAt(x, y) { ev('pointerdown', x, y); await wait(30); ev('pointerup', x, y); await wait(60); }
const spot = id => G().HS.find(h => h.id === id), mid = h => { const b = h.c || h.at ? null : h.box; return h.at || h.c || [(b[0] + b[2]) / 2, (b[1] + b[3]) / 2]; };
async function tap(id, dx = 0, dy = 0) { await idle(); const h = spot(id); if (!h) throw new Error(`no hot spot "${id}" in ${G().view}: ` + G().HS.map(h => h.id)); const c = mid(h), [x, y] = G().toCss(c[0] + dx, c[1] + dy); if (x < 0 || y < 0 || x > W || y > H) { bad++; log(`  FAIL  ${id} is off screen at ${x | 0},${y | 0}`); } await tapAt(x, y); await idle(); }
async function hold(i) { await idle(); if (G().sel === i) return; const e = D().querySelector(`.slot[data-i="${i}"]`); if (!e) throw new Error('not carrying ' + i + ': ' + S().inv); e.click(); await wait(40); }
const use = async (i, id) => { await hold(i); await tap(id); };
const click = async id => { D().getElementById(id).click(); await wait(300); };
async function home() { await idle(); if (!/^o\d$/.test(G().view)) { D().getElementById('back').click(); await wait(60); await idle(); if (!/^o\d$/.test(G().view)) { D().getElementById('back').click(); await wait(60); await idle(); } } }
async function goto(zone) { await home(); for (let i = 0; i < 4 && !(spot(zone)); i++) { D().getElementById('right').click(); await wait(60); await idle(); } await tapZone(zone); }
async function tapZone(zone) { const before = G().view; await tap(zone); await wait(100); await idle(); if (G().view === before) { log('        (centre of ' + zone + ' is covered here, turning)'); D().getElementById('right').click(); await wait(60); await idle(); if (spot(zone)) await tap(zone); await wait(100); await idle(); } }
async function drag(pts) { const p = pts.map(a => G().toCss(...a)); ev('pointerdown', ...p[0]); for (let i = 1; i < p.length; i++) for (let k = 1; k <= 8; k++) { ev('pointermove', p[i - 1][0] + (p[i][0] - p[i - 1][0]) * k / 8, p[i - 1][1] + (p[i][1] - p[i - 1][1]) * k / 8); await wait(12); } ev('pointerup', ...p.at(-1)); await wait(120); await idle(); }

const STEPS = {
  async title() { ok(D().getElementById('play').offsetHeight >= 44, 'title is up, play button is big enough'); },
  async intro() { await click('play'); await until(() => D().getElementById('ok'), 5000, 'intro'); await wait(400); },
  async room() { await click('ok'); ok(G().view === 'o0', 'in the room'); await wait(500); },
  async swipe() { const sx = W / 2 + 100; ev('pointerdown', sx, H * .5); for (let d = 0; d <= 200; d += 20) { ev('pointermove', sx - d, H * .5); await wait(16); } ev('pointerup', sx - 200, H * .5); await wait(100); await idle(); ok(G().view === 'o1', 'swipe left turns the room (' + G().view + ')'); for (let i = 0; i < 3; i++) { D().getElementById('right').click(); await wait(60); await idle(); } ok(G().view === 'o0', 'four turns come back round'); },
  async wrongFirst() { await goto('fire'); await tap('pot'); await tap('under'); ok(!F().fire, 'fire will not light with nothing'); await goto('cup'); await tap('cup'); ok(!F().cup, 'cupboard stays locked'); await goto('witch'); await tap('jar'); ok(!F().jar, 'jar stays in her lap'); await goto('gus'); await tap('gus'); ok(!F().fed, 'Gus still hungry'); await goto('box'); const s = G().pt('box', 'stud'); await drag([s[0], s[3], s[6]]); await wait(900); ok(!F().star, 'wrong star shape refused'); },
  async door() { await goto('door'); await tap('nose'); await tap('face', 0, 260); ok(F().met, 'the Door talks'); },
  async book() { await home(); for (let i = 0; i < 4 && !spot('book'); i++) { D().getElementById('right').click(); await wait(60); await idle(); } await tap('book'); await wait(200); ok(F().book, 'recipe book opens'); },
  async bottlesWrong() { await click('x'); await goto('shelf'); for (const i of [0, 1]) await tap('bottle' + i); await wait(300); ok(G().X.seq.length === 0 && !F().drawer, 'wrong bottle resets'); },
  async bottles() { await goto('shelf'); for (const i of [3, 0, 4, 6, 2]) await tap('bottle' + i); await until(() => F().drawer, 4000, 'drawer'); await wait(300); ok(1, 'bottles open the drawer'); },
  async crank() { await tap('drawer'); ok(S().inv.includes('crank'), 'took crank'); },
  async sock() { await goto('pegs'); await wait(200); },
  async feather() { await tap('hat'); ok(S().inv.includes('feather'), 'took feather'); },
  async dials() { await goto('chest'); for (let i = 0; i < 3; i++) for (let k = 0; k < [4, 3, 4][i]; k++) await tap('dial' + i); await wait(200); ok(!F().chest, 'chest shut on 4-3-4'); },
  async chest() { await goto('chest'); while (!F().chest && S().dial[2] !== 5) await tap('dial2'); await until(() => F().chest, 4000, 'chest'); await idle(); await wait(300); ok(1, 'chest opens on 4-3-5'); },
  async chestTake() { await tap('bellows'); await tap('halfA'); ok(S().inv.includes('bellows') && S().inv.includes('halfA'), 'took bellows and half a drawing'); },
  async log() { await goto('basket'); await tap('basket'); await wait(200); await tap('basket'); ok(S().inv.includes('log'), 'took log'); },
  async bellowsEarly() { await goto('fire'); await use('bellows', 'under'); ok(!F().fire && S().inv.includes('bellows'), 'bellows without a log do nothing lasting'); },
  async fire() { await use('log', 'under'); for (let i = 0; i < 3; i++) await use('bellows', 'under'); ok(F().fire, 'fire is lit'); await wait(500); },
  async ice() { await goto('counter'); await wait(200); await tap('bucket'); ok(S().inv.includes('ice'), 'took ice'); },
  async melt() { await goto('fire'); await use('ice', 'under'); await until(() => F().melted, 6000, 'melt'); await wait(200); },
  async key() { await tap('key'); ok(S().inv.includes('key'), 'took key'); },
  async cupboard() { await goto('cup'); await use('key', 'cup'); ok(F().cup, 'cupboard open'); await wait(300); },
  async cupTake() { await tap('cauli'); await tap('hand'); ok(S().inv.includes('cauli') && S().inv.includes('hand'), 'took cauliflower and hand'); },
  async tickle() { await goto('witch'); await wait(200); await hold('feather'); const h = spot('witch'), [x, y] = G().toCss(...mid(h)); await tapAt(x, y); await wait(1900); },
  async jar() { await idle(); ok(S().inv.includes('jar'), 'jar dropped'); },
  async reload() { const inv = S().inv.join(), hands = JSON.stringify(F()); await open_(); await ready(); ok(D().getElementById('play').textContent === 'Keep going', 'game remembered after a reload'); await click('play'); await until(() => G().view === 'o0' && !G().busy, 6000, 'resume'); ok(S().inv.join() === inv && JSON.stringify(F()) === hands, 'same things carried, same progress'); },
  async gusHungry() { await goto('gus'); await wait(200); },
  async feed() { await hold('cauli'); const [x, y] = G().toCss(...mid(spot('gus'))); await tapAt(x, y); await wait(3100); },
  async half() { await idle(); await wait(300); ok(F().fed, 'Gus is fed'); },
  async halfTake() { await tap('halfB'); ok(S().inv.includes('halfB'), 'took other half'); },
  async drawing() { await hold('halfA'); await hold('halfB'); await wait(500); ok(F().drawing && S().inv.includes('drawing'), 'halves joined'); },
  async gusStand() { await click('x'); await goto('gus2'); await wait(300); ok(G().view === 'gusB', 'Gus is on the rug'); },
  async catchToot() { await use('jar', 'gus'); ok(S().inv.includes('toot'), 'caught a toot'); },
  async windowDark() { await goto('window'); await wait(200); },
  async fog() { await use('toot', 'pane'); ok(F().fog && S().inv.includes('jar'), 'window fogged, jar back'); await wait(400); },
  async stars() { await tap('boxlink'); await idle(); const s = G().pt('box', 'stud'); await drag([0, 1, 4, 7].map(i => s[i])); await wait(200); },
  async starbox() { const s = G().pt('box', 'stud'); await drag([7, 8, 5, 4].map(i => s[i])); await until(() => F().star, 4000, 'star box'); await wait(300); ok(1, 'star box opens (two strokes)'); },
  async bean() { await tap('bean'); ok(S().inv.includes('bean'), 'took moonbean'); },
  async music() { await goto('music'); await use('crank', 'mbox'); ok(F().crank, 'crank fitted, tune played'); },
  async toads() { for (const i of [0, 0, 1, 4]) await tap('toad' + i); ok(!F().toads, 'wrong tune ignored'); for (const i of [0, 0, 4, 4, 5, 5, 4]) await tap('toad' + i); await until(() => F().toads, 5000, 'toads'); await wait(300); },
  async stinkcap() { await tap('mdrawer'); ok(S().inv.includes('stinkcap'), 'took stinkcap'); },
  async clockEmpty() { await goto('clock'); await wait(200); await tap('face'); await use('hand', 'face'); ok(F().hand, 'long hand fitted'); },
  async clock() { const c = G().pt('clock', 'c'), R = Math.abs(G().pt('clock', 'r')[1] - c[1]), at = (n, r) => [c[0] + Math.sin(n * Math.PI / 6) * R * r, c[1] - Math.cos(n * Math.PI / 6) * R * r]; await drag([at(6, .8), at(5, .8), at(4, .8), at(3, .8), at(2, .8)]); ok(S().hands[1] === 2, 'long hand on 2 (' + S().hands + ')'); await drag([at(12, .35), at(11, .35), at(10, .35), at(9, .35), at(8, .35), at(7, .35)]); await until(() => F().clock, 4000, 'clock at ' + S().hands); await idle(); await wait(300); ok(1, 'clock mouse is out'); },
  async cheese() { await tap('hatch'); ok(S().inv.includes('cheese'), 'took cheese'); },
  async potEarly() { await goto('fire'); await use('jar', 'pot'); ok(S().inv.includes('jar'), 'no potion before it is brewed'); },
  async brew() { for (const i of ['cheese', 'bean', 'stinkcap']) await use(i, 'pot'); ok(S().in.length === 3, 'three ingredients in'); },
  async stir() { for (let i = 0; i < 3; i++) await tap('pot'); ok(F().brewed, 'potion brewed'); await wait(300); },
  async potion() { await use('jar', 'pot'); ok(S().inv.includes('potion'), 'potion in the jar'); },
  async drink() { await goto('gus2'); await use('potion', 'gus'); ok(F().drunk, 'Gus drank it'); await wait(200); },
  async wrongWay() { await tap('gus'); await wait(200); const [x, y] = G().toCss(...mid(spot('finger'))); await tapAt(x, y); await wait(1500); },
  async wrongWay2() { await idle(); ok(!F().won, 'wrong direction does not win'); await tap('gus'); await wait(300); ok(G().X.dir === 3, 'bottom faces the Door'); },
  async blast() { const [x, y] = G().toCss(...mid(spot('finger'))); await tapAt(x, y); await wait(3000); },
  async yuck() { await wait(1900); },
  async out() { await until(() => F().won, 9000, 'win'); await wait(2600); },
  async win() { await until(() => D().getElementById('win').classList.contains('on'), 9000, 'win card'); await wait(900); ok(F().won, `escaped with ${S().toots} toots`); },
  async again() { await click('again'); await until(() => D().getElementById('ok'), 6000, 'new game'); await click('ok'); ok(!S().inv.length && !F().won && !F().fire, 'play again starts clean'); await idle(); },
  async hint() { await click('hint'); await wait(200); ok(D().querySelector('#boxin .now').textContent.length > 10, 'first hint shows'); await click('more'); await click('more'); ok(/drop, heart, star, moon, lightning/.test(D().getElementById('boxin').textContent), 'third hint gives the answer'); },
};
const ready = () => until(() => D() && D().body && D().body.classList.contains('ready'), 90000, 'loading');
(async () => {
  try { if (!q.has('keep')) localStorage.removeItem(KEY); } catch { }
  log(`${W} x ${H}`); await open_(); f.contentWindow.addEventListener('error', e => { bad++; log('  FAIL  script error: ' + e.message + ' ' + e.lineno); }); f.contentWindow.addEventListener('unhandledrejection', e => { bad++; log('  FAIL  promise: ' + (e.reason && e.reason.message)); });
  const t0 = performance.now(); try { await ready(); log(`loaded in ${((performance.now() - t0) / 1000).toFixed(1)}s`); for (const k in STEPS) { log(k); await STEPS[k](); if (k === stop) { log('STOPPED at ' + k); return; } } } catch (e) { bad++; log('  FAIL  ' + e.message + ' in ' + (G() && G().view)); }
  log(bad ? `DONE: ${bad} problem(s)` : 'DONE: everything passed'); document.title = bad ? 'FAILED' : 'PASSED';
})();
