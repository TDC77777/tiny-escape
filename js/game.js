import { META } from './scenes.js';
import { PW, PH, cv, cx, img, cam, loadAll, resize, toPic, toCss, setT, pic, spr, rectOf, glow, HOT, WARM, LIME, PALE, PUFF, PUFF2, SMOKE, clearP, add, gas, sparkle, starPath, stepP, drawP, flames, candleGlow, reduced } from './stage.js';
import { sfx, fart, toadToot, unlock, suspend, setMuted, setMusic, toadNotes } from './audio.js';
import { TITLE, ANSWERS, ITEMS, DOOR, GUS_HUNGRY, GUS_FED, WITCH, HINTS } from './theme.js';

const $ = i => document.getElementById(i), R = (a, b) => a + Math.random() * (b - a), wait = ms => new Promise(r => setTimeout(r, ms));
const KEY = 'toot-and-trouble-1';
const fresh = () => ({ f: {}, inv: [], got: {}, dial: [0, 0, 0], hands: [12, 6], in: [], stirs: 0, pumps: 0, toots: 0, hints: 0, secs: 0, seen: {} });
let S = fresh(), sel = null, view = 'title', az = 0, busy = false, T = 0, spin = null, trans = null, msgT = 0;
const F = () => S.f, has = i => S.inv.includes(i);
// While something is playing out nothing is written, so closing the app halfway never loses an item.
const save = force => { if (busy && force !== true) return; try { localStorage.setItem(KEY, JSON.stringify(S)); } catch { } };
const load = () => { try { const s = JSON.parse(localStorage.getItem(KEY)); return s && s.f ? { ...fresh(), ...s } : null; } catch { return null; } };
const store = (k, v) => { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch { return null; } };

// ---------- temporary things (never saved)
const X = { seq: [], up: {}, lit: -1, litAt: 0, puff: {}, spoon: 0, doorFace: 'sleepy', doorT: 0, dir: 1, shake: 0, strain: 0, giggle: 0, eat: 0, taps: [], path: [], done: [], iceT: 0, drag: null, line: { door: 0, gus: 0, witch: 0 }, end: null, fogT: 0, blink: 0, toadSay: 0, flash: 0, half: 0 };

// ---------- words
function say(text, ms) { const e = $('say'); e.textContent = text; e.classList.add('on'); clearTimeout(msgT); msgT = setTimeout(() => e.classList.remove('on'), ms || 2200 + text.length * 48); }
const hush = () => { clearTimeout(msgT); $('say').classList.remove('on'); };
const toot = (x, y, o = {}, kind = 'small') => { gas(x, y, o); fart(kind); S.toots++; if (kind !== 'grand') save(); };
const word = (s, x, y, r = 74, c = '#d6f56b') => add({ k: 'txt', s, x, y, r, c, vy: -70, life: 1.3, rot: R(-.14, .14), gr: 16 });
const run = async fn => { if (busy) return; busy = true; try { await fn(); } finally { busy = false; save(); spots(); bar(); } };

// ---------- inventory
const pics = {};
function bar() {
  const b = $('bar'); $('inv').classList.toggle('empty', !S.inv.length);
  const old = new Set([...b.children].map(c => c.dataset.i)); b.textContent = '';
  for (const i of S.inv) {
    const e = document.createElement('button'); e.className = 'slot' + (sel === i ? ' sel' : '') + (old.has(i) ? '' : ' new'); e.dataset.i = i; e.setAttribute('aria-label', ITEMS[i][0]); e.setAttribute('aria-pressed', sel === i);
    const m = document.createElement('img'); m.src = pics[i]; m.alt = ''; m.draggable = false; e.append(m); b.append(e);
    e.onclick = () => { unlock(); tapSlot(i); };
  }
  const n = $('name'); if (sel) { n.textContent = ITEMS[sel][0]; n.append(Object.assign(document.createElement('small'), { textContent: 'Tap where to use it, or tap it again to look' })); n.classList.add('on'); } else n.classList.remove('on');
  document.body.classList.toggle('holding', !!sel);
}
function tapSlot(i) {
  if (busy) return;
  if (sel && sel !== i && ((sel === 'halfA' && i === 'halfB') || (sel === 'halfB' && i === 'halfA'))) return join();
  if (sel === i) { inspect(i); sel = null; } else { sel = i; sfx.tap(); }
  bar();
}
function join() { S.inv = S.inv.filter(x => x !== 'halfA' && x !== 'halfB'); S.inv.push('drawing'); F().drawing = 1; sel = null; sfx.open(); save(); bar(); closeBox(); setTimeout(() => inspect('drawing'), 250); }
function take(i, x, y, text) { if (has(i)) return; S.inv.push(i); S.got[i] = 1; sfx.pick(); if (x != null) sparkle(x, y); bar(); save(); spots(); say(text || `You found: ${ITEMS[i][0]}!`); }
function lose(i) { S.inv = S.inv.filter(x => x !== i); if (sel === i) sel = null; bar(); save(); }
const wrong = i => { sfx.no(); say(['That doesn’t go there.', 'Hmm. Nothing happens.', `The ${ITEMS[i][0].toLowerCase()} isn’t much help here.`][Math.random() * 3 | 0]); sel = null; bar(); };

// ---------- pop-up box
let boxClose = null;
function box(html, cls = '', onClose) { const b = $('box'); b.className = cls; $('boxin').innerHTML = html; $('veil').classList.add('on'); boxClose = onClose; hush(); const f = $('boxin').querySelector('button:not(.x)') || $('x'); f && f.focus({ preventScroll: true }); }
function closeBox() { if (!$('veil').classList.contains('on')) return; $('veil').classList.remove('on'); const c = boxClose; boxClose = null; c && c(); cv.focus({ preventScroll: true }); }
function inspect(i) {
  sfx.cloth(); const both = (i === 'halfA' || i === 'halfB') && has('halfA') && has('halfB');
  box(`<img class="big${/half|draw/.test(i) ? ' paper' : ''}" src="${pics[i]}" alt=""><h2>${ITEMS[i][0]}</h2><p>${both ? 'The torn edges match!' : ITEMS[i][1]}</p>${both ? '<button id="join">Fit them together</button>' : ''}`);
  if (both) $('join').onclick = join;
}
function book() {
  sfx.cloth(); F().book = 1; save(); const row = (i, t) => `<li class="${S.in.includes(i) ? 'in' : ''}"><img src="${pics[i]}" alt=""><span>${t}</span></li>`;
  box(`<h2>The Grand Toot</h2><p class="sub">Strong enough to flatten a door</p><ul>${row('bean', '1 moonbean, locked up under the stars')}${row('stinkcap', '1 stinkcap, guarded by the toad choir')}${row('cheese', '1 boggy cheese, kept by the clock mouse')}</ul><p>Heat a cauldron. Drop them in. Stir three times. Serve to one zombie, then <b>stand well back</b>.</p>`, 'page');
}

// ---------- hints
let hintAt = -1, hintTier = 0;
function hint(more) {
  const L = HINTS({ ...F(), won: F().won }), i = L.findIndex(h => !h.done && h.ready); if (i < 0) return;
  if (i !== hintAt) { hintAt = i; hintTier = 0; } else if (more) hintTier = Math.min(2, hintTier + 1);
  if (more !== false) S.hints++; save();
  const t = L[i].t; box(`<img class="big small" src="${pics.toad}" alt=""><h2>Psst…</h2>${t.slice(0, hintTier + 1).map((s, k) => `<p class="${k === hintTier ? 'now' : 'was'}">${s}</p>`).join('')}${hintTier < 2 ? `<button id="more">${hintTier ? 'Just tell me' : 'Another hint'}</button>` : ''}`, 'hint', () => { X.show = T + 2.4; });
  if (hintTier < 2) $('more').onclick = () => { sfx.tap(); hint(true); };
}

// ---------- the places you can go
const M = v => META[v], pt = (v, n) => M(v).pt[n], B = (v, n) => M(v).rect[n];
const grow = (b, k) => [b[0] - k, b[1] - k, b[2] + k, b[3] + k];
const Z = () => { // zones in the room, by corner view
  const f = F(), L = [['fire', 'Cauldron'], ['shelf', 'Potion shelf'], ['door', 'Door'], ['pegs', 'Hat pegs'], ['chest', 'Green chest'], ['basket', 'Basket'], ['window', 'Window'], ['box', 'Purple box'], ['clock', 'Tall clock'], ['cup', 'Cupboard', 'kitchen'], ['counter', 'Kitchen counter', 'kitchen'], ['music', 'Toad choir'], ['mbox', 'Music box', 'music'], ['witch', 'Sleeping witch'], ['book', 'Recipe book']];
  L.push(f.fed ? ['gus2', 'Gus the zombie', 'gusB'] : ['gus', 'Gus the zombie', 'gusA']); if (f.fed && !S.got.halfB) L.push(['gus', 'Crate', 'gusA']);
  return L;
};
const VIEWS = {
  fire: {
    spots() {
      const f = F(), b = B('fire', 'cauldron'), p = pt('fire', 'fire'), h = pt('fire', 'hearth'), t = pt('fire', 'portrait'), k = pt('fire', 'batp');
      const L = [{ id: 'pot', label: 'Cauldron', b: [b[0] - 20, b[1] - 230, b[2] + 20, b[1] + (b[3] - b[1]) * .66], act: pot }, { id: 'under', label: 'Fire under the cauldron', b: [b[0] - 60, b[1] + (b[3] - b[1]) * .66, b[2] + 60, b[3] + 60], act: under },
        { id: 'toadpic', label: 'Portrait', c: t, r: 150, act: i => i ? wrong(i) : (sfx.talk(3), say('“Sir Croaksworth. Employee of the Month since 1702.”')) }, { id: 'bat', label: 'Bat', c: k, r: 80, act: batTap(k) }];
      if (f.melted && !S.got.key) L.push({ id: 'key', label: 'Brass key', c: h, r: 90, act: () => take('key', ...h, 'A brass key, free at last!') });
      return L;
    },
    draw() {
      const f = F(), p = pt('fire', 'fire'), b = pt('fire', 'broth'), rx = pt('fire', 'brothx')[0] - b[0];
      pic('fire'); const n = f.brewed ? 4 : S.in.length; if (n) pic(`fire__broth${n}`, ...xywh('fire', `broth${n}`)); if (f.log) pic('fire__log', ...xywh('fire', 'log'));
      if (f.fire) { glow('fire__glow', .8 + .12 * Math.sin(T * 7) + .08 * Math.sin(T * 17.3)); flames(p[0], p[1] + 20, 150, 130); if (Math.random() < .16) bubble(b[0] + R(-.75, .75) * rx, b[1] - R(0, 8), n); if (Math.random() < .035) steam(b[0] + R(-.6, .6) * rx, b[1] - 30, f.brewed); }
      else if (f.log && S.pumps) flames(p[0], p[1] + 26, 60, 30 + S.pumps * 18);
      const sw = X.spoon > 0 ? Math.sin(X.spoon * 14) : 0; spr('fire', 'spoon', { dx: sw * 46, rot: sw * .13, py: .95 });
      if (X.iceT > 0 && !f.melted) { const h = pt('fire', 'hearth'), u = X.iceT; cx.save(); cx.translate(h[0], h[1] + 40); cx.globalAlpha = .55; cx.fillStyle = '#9fd8ef'; cx.beginPath(); cx.ellipse(0, 6, 90 * (1.25 - u), 20 * (1.25 - u), 0, 0, 7); cx.fill(); cx.globalAlpha = 1; cx.drawImage(img.item_ice, -95 * (.45 + .55 * u), -190 * u, 190 * (.45 + .55 * u), 200 * u); cx.restore(); }
      if (f.melted && !S.got.key) { const h = pt('fire', 'hearth'); cx.save(); cx.globalAlpha = .5; cx.fillStyle = '#9fd8ef'; cx.beginPath(); cx.ellipse(h[0], h[1] + 46, 100, 20, 0, 0, 7); cx.fill(); cx.restore(); cx.drawImage(img.item_key, h[0] - 85, h[1] - 70 + Math.sin(T * 3) * 4, 170, 170); }
      for (const [i, q] of pt('fire', 'flames').entries()) candleGlow(...q, T, i, 110);
    },
  },
  shelf: {
    spots() {
      const L = ANSWERS && [0, 1, 2, 3, 4, 5, 6].map(i => ({ id: 'bottle' + i, label: ['Red bottle, heart', 'Grey bottle', 'Yellow bottle, lightning', 'Blue bottle, drop', 'Green bottle, star', 'Brown bottle', 'Purple bottle, moon'][i], b: grow(rectOf('shelf', 'bottle' + i), 2), act: it => it ? wrong(it) : bottle(i) }));
      const d = B('shelf', 'drawer'); L.push({ id: 'drawer', label: 'Drawer', b: d, act: it => it ? wrong(it) : F().drawer ? (S.got.crank ? say('Empty now.') : take('crank', (d[0] + d[2]) / 2, (d[1] + d[3]) / 2, 'A little crank! What does it turn?')) : (sfx.no(), say('“Ribbit. Potions first.” It’s shut tight.')) });
      L.push({ id: 'ball', label: 'Crystal ball', c: pt('shelf', 'ball'), r: 100, act: it => it ? wrong(it) : (sfx.star(), sparkle(...pt('shelf', 'ball')), say('The crystal ball shows your future. It looks… windy.')) }, { id: 'eyes', label: 'Jar of eyeballs', c: pt('shelf', 'jar'), r: 100, act: it => it ? wrong(it) : (sfx.pop(), say('Googly eyes. The label says “spare”.')) });
      return L;
    },
    draw() {
      pic('shelf'); if (F().drawer) { pic('shelf__open', ...xywh('shelf', 'open')); if (!S.got.crank) { const d = B('shelf', 'drawer'); cx.drawImage(img.item_crank, (d[0] + d[2]) / 2 - 120, d[1] - 96 + Math.sin(T * 3) * 6, 240, 240); } }
      for (let i = 0; i < 7; i++) { const u = X.up[i] || 0, on = X.seq.includes(i) || F().drawer && ANSWERS.bottles.includes(i); X.up[i] = u + ((on ? 1 : 0) - u) * .2; const b = rectOf('shelf', 'bottle' + i); if (on) { cx.save(); cx.globalCompositeOperation = 'lighter'; cx.globalAlpha *= .8 * u; cx.drawImage(PALE, (b[0] + b[2]) / 2 - 120, b[1] - 20, 240, 300); cx.restore(); } const q = X.puff['b' + i] || 0; spr('shelf', 'bottle' + i, { dy: -26 * u, sy: 1 + q * .12, sx: 1 - q * .08, rot: q * .1 * Math.sin(T * 30) }); }
    },
  },
  door: {
    spots() { const n = pt('door', 'nose'), k = pt('door', 'knob'), b = pt('door', 'bat'); return [{ id: 'nose', label: 'The Door’s nose', c: n, r: 95, act: i => i ? doorItem(i) : honk() }, { id: 'face', label: 'The Door', b: B('door', 'door'), act: i => i ? doorItem(i) : doorTalk() }, { id: 'knob', label: 'Doorknob', c: k, r: 70, act: i => i ? doorItem(i) : (sfx.no(), say('“Hands off the jewellery.” Locked.')) }]; },
    draw() { pic('door'); if (X.doorT > T) pic(`door__${X.doorFace}`, ...xywh('door', X.doorFace)); else if (Math.random() < .012) { const n = pt('door', 'nose'); add({ k: 'txt', s: 'z', x: n[0] + 60, y: n[1] - 30, vx: 40, vy: -70, r: 46, c: '#e6dcff', life: 1.8 }); } },
  },
  pegs: {
    spots() { const [a, b] = pt('pegs', 'sock'), h = pt('pegs', 'hat'), br = pt('pegs', 'broom'); const L = [{ id: 'sock', label: 'Stripy sock', b: [a[0] - 170, a[1], a[0] + 130, b[1]], act: i => i ? wrong(i) : (sfx.cloth(), say('One of Madam Mildew’s stripy socks. Every stripe has its own little shape.')) }, { id: 'hat', label: 'Witch’s hat', c: h, r: 150, act: i => i ? wrong(i) : S.got.feather ? (sfx.cloth(), say('Her second-best hat.')) : take('feather', ...h, 'You pluck the feather from the hat. Ooh, tickly!') }, { id: 'broom', label: 'Broom', b: [br[0] - 70, br[1] - 420, br[0] + 90, br[1] + 520], act: i => i ? wrong(i) : (sfx.whoosh(), say('A Whooshmaster 3000. It only answers to witches.')) }]; return L; },
    draw() { pic('pegs'); if (!S.got.feather) spr('pegs', 'feather', { rot: Math.sin(T * 1.6) * .03, px: .1 }); },
  },
  chest: {
    spots() {
      if (F().chest) { const L = []; for (const i of ['bellows', 'halfA']) if (!S.got[i]) { const b = rectOf('chest', i), c = [(b[0] + b[2]) / 2, (b[1] + b[3]) / 2]; L.push({ id: i, label: ITEMS[i][0], b: grow(b, 14), act: () => take(i, ...c, i === 'halfA' ? 'Half of a crayon drawing. Who has the rest?' : null) }); } L.push({ id: 'in', label: 'Open chest', b: B('chest', 'all'), act: i => i ? wrong(i) : say(L.length > 1 ? 'Ooh, treasure.' : 'Just a soft purple lining left.') }); return L; }
      const d = pt('chest', 'dial'), ic = pt('chest', 'icon'); return [0, 1, 2].map(i => ({ id: 'dial' + i, label: ['Bats', 'Pumpkins', 'Candles'][i] + ': ' + S.dial[i], b: [d[i][0] - 98, ic[i][1] - 85, d[i][0] + 98, d[i][1] + 105], act: it => it ? wrong(it) : dial(i) })).concat([{ id: 'lid', label: 'Chest lid', b: B('chest', 'lid'), act: i => i ? wrong(i) : (sfx.no(), say('Locked. A bat, a pumpkin and a candle… How many of each are in this hut?')) }]);
    },
    draw() {
      pic('chest'); if (F().chest) { pic('chest__open', ...xywh('chest', 'open')); for (const i of ['bellows', 'halfA']) if (!S.got[i]) spr('chest', i, { dy: Math.sin(T * 2.6 + (i === 'halfA')) * 4 }); }
      const d = pt('chest', 'dial'), ic = pt('chest', 'icon'), [w0, w1] = pt('chest', 'dialw'), w = Math.abs(w1[0] - w0[0]), h = Math.abs(w1[1] - w0[1]);
      for (let i = 0; i < 3; i++) { icon(['bat', 'pumpkin', 'candle'][i], ...ic[i], 46); const u = X['d' + i] || 0; X['d' + i] = Math.max(0, u - .09); cx.save(); cx.beginPath(); cx.rect(d[i][0] - w / 2, d[i][1] - h / 2, w, h); cx.clip(); cx.font = `800 ${h * .86}px ui-rounded, "SF Pro Rounded", system-ui, sans-serif`; cx.textAlign = 'center'; cx.textBaseline = 'middle'; cx.fillStyle = '#3a2350'; cx.fillText(S.dial[i], d[i][0], d[i][1] + 4 + u * h); if (u) cx.fillText((S.dial[i] + 9) % 10, d[i][0], d[i][1] + 4 + (u - 1) * h); const g = cx.createLinearGradient(0, d[i][1] - h / 2, 0, d[i][1] + h / 2); g.addColorStop(0, 'rgba(58,35,80,.55)'); g.addColorStop(.3, 'rgba(58,35,80,0)'); g.addColorStop(.7, 'rgba(58,35,80,0)'); g.addColorStop(1, 'rgba(58,35,80,.55)'); cx.fillStyle = g; cx.fillRect(d[i][0] - w / 2, d[i][1] - h / 2, w, h); cx.restore(); }
    },
  },
  basket: {
    spots() { const b = B('basket', 'basket'), c = [(b[0] + b[2]) / 2, (b[1] + b[3]) / 2]; return [{ id: 'basket', label: F().blanket ? (S.got.log ? 'Empty basket' : 'Log') : 'Blanket', b, act: i => i ? wrong(i) : !F().blanket ? (F().blanket = 1, sfx.cloth(), toot(...c, { n: 6, power: 120 }, 'squeak'), say('You whip off the blanket. Pfft! There’s a log under here.'), save(), spots()) : S.got.log ? say('Just a few twigs left.') : (F().gotLog = 1, take('log', ...c, 'A nice dry log!')) }]; },
    draw() { pic('basket'); if (F().blanket) { pic('basket__off', ...xywh('basket', 'off')); if (!S.got.log) spr('basket', 'log'); } },
  },
  window: {
    spots() { const b = pt('window', 'bat'); return [{ id: 'pane', label: 'Window pane', b: B('window', 'pane'), act: pane }, { id: 'bat', label: 'Bat', c: b, r: 130, act: batTap(b) }, { id: 'boxlink', label: 'Purple box', b: B('window', 'box'), act: () => go('box') }]; },
    draw() { pic('window'); sky(B('window', 'pane')); spr('window', 'frame'); candleGlow(...pt('window', 'candle'), T, 3, 130); },
  },
  box: {
    spots() { if (F().star) { const b = rectOf('box', 'bean'), c = [(b[0] + b[2]) / 2, (b[1] + b[3]) / 2]; return [{ id: 'bean', label: S.got.bean ? 'Open box' : 'Moonbean', b: grow(b, 30), act: i => i ? wrong(i) : S.got.bean ? say('Nothing but gold velvet.') : take('bean', ...c, 'A moonbean! It’s smiling at you.') }]; } return [{ id: 'studs', label: 'Nine brass studs', b: B('box', 'lid'), act: i => i ? wrong(i) : say(F().fog ? 'Nine studs, three rows of three. Drag your finger from stud to stud, like the drawing on the window.' : 'Nine shiny studs, three rows of three. Drag from one to the next to draw a line. But draw what?') }]; },
    draw() {
      pic('box'); if (F().star) { pic('box__open', ...xywh('box', 'open')); if (!S.got.bean) { const b = rectOf('box', 'bean'); cx.save(); cx.globalCompositeOperation = 'lighter'; cx.globalAlpha *= .5 + .2 * Math.sin(T * 3); cx.drawImage(PALE, (b[0] + b[2]) / 2 - 260, (b[1] + b[3]) / 2 - 260, 520, 520); cx.restore(); spr('box', 'bean', { dy: Math.sin(T * 2.4) * 6 }); } return; }
      const s = pt('box', 'stud'); X.fade = X.bad ? Math.max(0, (X.fade || 1) - .03) : 1; if (X.bad && !X.fade) { X.bad = 0; X.done = []; }
      const col = X.bad ? '#ff7a6a' : '#fff0a0'; cx.save(); cx.globalAlpha *= X.fade; cx.lineCap = 'round'; const L = X.done.map(e => [s[+e[0]], s[+e[1]]]); if (X.drag && X.drag.k === 'star' && X.drag.last != null && X.drag.p) L.push([s[X.drag.last], X.drag.p]);
      for (const [w, a] of [[34, .25], [18, .9]]) { cx.lineWidth = w; cx.strokeStyle = col; const g = cx.globalAlpha; cx.globalAlpha = g * a; for (const [a1, b1] of L) { cx.beginPath(); cx.moveTo(...a1); cx.lineTo(...b1); cx.stroke(); } cx.globalAlpha = g; }
      const on = new Set(X.done.join('')); if (X.drag && X.drag.last != null) on.add('' + X.drag.last); cx.fillStyle = col; for (const i of on) { starPath(cx, ...s[+i], 44, T * .6); cx.fill(); } cx.restore();
    },
  },
  clock: {
    spots() { const c = pt('clock', 'c'), r = Math.abs(pt('clock', 'r')[1] - c[1]), h = B('clock', 'hatch'), m = [(h[0] + h[2]) / 2, (h[1] + h[3]) / 2]; const L = [{ id: 'face', label: 'Clock face', c, r, act: i => i === 'hand' ? clockHand() : i ? wrong(i) : say(F().hand ? (F().clock ? 'Ten past seven, for ever and ever.' : 'Drag the hands around the clock.') : 'The long hand is missing! There’s just a little hole in the middle.') }]; L.push({ id: 'hatch', label: F().clock ? 'Clock mouse' : 'Little hatch', b: h, act: i => i ? wrong(i) : !F().clock ? (sfx.no(), say('Something behind the little hatch is squeaking.')) : S.got.cheese ? (sfx.star(), say('“Squeak.” The mouse is glad it’s gone.')) : take('cheese', ...m, 'Boggy cheese. The mouse can’t wait to be rid of it.') }); return L; },
    draw() {
      pic('clock'); if (F().clock) { pic('clock__open', ...xywh('clock', 'open')); if (!S.got.cheese) spr('clock', 'cheese', { dy: Math.abs(Math.sin(T * 3)) * -5 }); }
      const c = pt('clock', 'c'), r = Math.abs(pt('clock', 'r')[1] - c[1]), [h, m] = X.hv || S.hands; hands(cx, c[0], c[1], r, h, F().hand ? m : null);
    },
  },
  kitchen: {
    spots() {
      const f = F(), b = pt('kitchen', 'bucket'), t = pt('kitchen', 'tea'), k = pt('kitchen', 'bat'), c = B('kitchen', 'cup'), L = [];
      if (f.cup) for (const [i, s] of [['cauli', 'cauli'], ['hand', 'longhand']]) if (!S.got[i]) { const q = rectOf('kitchen', s); L.push({ id: i, label: ITEMS[i][0], b: grow(q, 26), act: () => take(i, (q[0] + q[2]) / 2, (q[1] + q[3]) / 2, i === 'cauli' ? 'A cauliflower. It looks a lot like a brain…' : 'A long clock hand, in with the plates. Witches!') }); }
      L.push({ id: 'cup', label: 'Cupboard', b: c, act: i => i === 'key' ? run(async () => { lose('key'); sfx.dial(); await wait(260); f.cup = 1; sfx.open(); sparkle((c[0] + c[2]) / 2, (c[1] + c[3]) / 2); say('Click! The cupboard swings open.'); }) : i ? wrong(i) : f.cup ? say('Just the good mugs left.') : (sfx.no(), say('Locked. There’s a little brass keyhole.')) });
      L.push({ id: 'bucket', label: S.got.ice ? 'Bucket of ice' : 'Block of ice', c: [b[0], b[1] - 60], r: 160, act: i => i ? wrong(i) : S.got.ice ? say('Brrr. Only little cubes left.') : (f.gotIce = 1, take('ice', ...b, 'A block of ice with a key stuck inside!')) }, { id: 'tea', label: 'Teapot', c: t, r: 120, act: i => i ? wrong(i) : (toot(t[0] + 90, t[1] - 30, { n: 5, dx: 1, dy: -.6, size: 24 }, 'squeak'), say('Even the teapot does it.')) }, { id: 'bat', label: 'Bat', c: k, r: 120, act: batTap(k) });
      return L;
    },
    draw() { const f = F(); pic('kitchen'); if (f.cup) { pic('kitchen__open', ...xywh('kitchen', 'open')); if (!S.got.cauli) spr('kitchen', 'cauli'); if (!S.got.hand) spr('kitchen', 'longhand'); } if (!S.got.ice) { spr('kitchen', 'ice'); if (Math.random() < .012) { const b = pt('kitchen', 'bucket'); sparkle(b[0] + R(-60, 60), b[1] - 110, 1, 20); } } candleGlow(...pt('kitchen', 'candle'), T, 4, 120); },
  },
  music: {
    spots() {
      const L = [0, 1, 2, 3, 4, 5].map(i => ({ id: 'toad' + i, label: ['Red', 'Orange', 'Yellow', 'Green', 'Blue', 'Purple'][i] + ' toad', b: rectOf('music', 'toad' + i), act: it => it ? wrong(it) : toad(i) })), d = B('music', 'drawer'), b = B('music', 'box');
      L.push({ id: 'mbox', label: 'Music box', b: grow(b, 10), act: i => i === 'crank' ? run(async () => { lose('crank'); F().crank = 1; sfx.dial(); say('The crank fits! Round and round…'); await wait(500); await tune(); }) : i ? wrong(i) : F().crank ? run(tune) : (sfx.no(), say('A music box with six coloured lights, and a hole in its side where a handle should go.')) });
      L.push({ id: 'mdrawer', label: 'Drawer', b: d, act: i => i ? wrong(i) : !F().toads ? (sfx.no(), say('“Ahem. Sing with us first,” say the toads.')) : S.got.stinkcap ? say('Empty. It still smells of socks.') : take('stinkcap', (d[0] + d[2]) / 2, d[1], 'A stinkcap mushroom. Phwoar!') });
      return L;
    },
    draw() {
      pic('music'); if (F().toads) { pic('music__open', ...xywh('music', 'open')); if (!S.got.stinkcap) spr('music', 'stinkcap', { dy: -Math.abs(Math.sin(T * 2.5)) * 8 }); }
      if (F().crank) { const c = pt('music', 'crankc'); X.turn = (X.turn || 0) + (X.lit >= 0 ? .16 : 0); const k = Math.cos(X.turn), b = rectOf('music', 'crank'); cx.save(); cx.translate(0, c[1]); cx.scale(1, k); cx.translate(0, -c[1]); spr('music', 'crank'); cx.restore(); }
      if (X.lit >= 0) { const g = pt('music', 'gem')[X.lit], a = Math.max(0, 1 - (T - X.litAt) * 1.7); cx.save(); cx.globalCompositeOperation = 'lighter'; cx.globalAlpha *= a; cx.drawImage(HOTS[X.lit], g[0] - 170, g[1] - 170, 340, 340); cx.drawImage(PALE, g[0] - 34, g[1] - 34, 68, 68); cx.restore(); }
      for (let i = 0; i < 6; i++) { const p = X.puff[i] || 0; X.puff[i] = Math.max(0, p - .035); const br = Math.sin(T * 2 + i * 1.3) * .012; spr('music', 'toad' + i, { sx: 1 + p * .2 + br, sy: 1 + (p > .5 ? -.12 : .1) * p - br }); }
    },
  },
  witch: {
    spots() { const n = pt('witch', 'nose'), b = rectOf('witch', 'sleep'), j = rectOf('witch', 'jar'); const L = [{ id: 'witch', label: 'Madam Mildew', b, act: witchTap }]; if (!F().jar) L.unshift({ id: 'jar', label: 'Jar in her lap', b: grow(j, 10), act: i => i ? witchTap(i) : (sfx.snore(), say(WITCH[1])) }); return L; },
    draw() {
      pic('witch'); if (F().fire) glow('witch__glow', .8 + .1 * Math.sin(T * 8)); const br = Math.sin(T * 1.5) * .008;
      if (X.giggle > T) spr('witch', 'giggle', { rot: Math.sin(T * 26) * .018, sy: 1 + Math.sin(T * 26) * .012 }); else { spr('witch', F().jar ? 'empty' : 'sleep', { sy: 1 + br }); if (Math.floor(T * 60) % 150 === 0) snore(); }
    },
  },
  gusA: {
    spots() { const b = rectOf('gusA', 'sit'); if (!F().fed) return [{ id: 'gus', label: 'Gus the zombie', b, act: gusA }]; const h = rectOf('gusA', 'half'); return S.got.halfB ? [{ id: 'crate', label: 'Crate', b: grow(h, 90), act: i => i ? wrong(i) : say('Still warm.') }] : [{ id: 'halfB', label: 'Torn drawing', b: grow(h, 40), act: () => take('halfB', (h[0] + h[2]) / 2, (h[1] + h[3]) / 2, 'The other half of a drawing! Slightly squashed.') }]; },
    draw() {
      const gone = F().fed && !X.eat; pic('gusA'); if (gone) pic('gusA__gone', ...xywh('gusA', 'gone')); if (F().fire) glow(gone ? 'gusA__glow2' : 'gusA__glow', .8 + .1 * Math.sin(T * 8));
      if (gone) { if (!S.got.halfB) spr('gusA', 'half', { dy: Math.sin(T * 3) * 4 }); }
      else { const m = X.eat === 1 ? Math.abs(Math.sin(T * 13)) : 0, sh = X.eat === 2 ? Math.sin(T * 50) * 5 : 0; spr('gusA', X.eat ? 'eat' : 'sit', { sy: 1 + Math.sin(T * 1.7) * .007 - m * .02, dx: sh, rot: X.eat ? 0 : Math.sin(T * .9) * .006 }); if (X.eat === 1) { const q = pt('gusA', 'mouth'); cx.drawImage(img.item_cauli, q[0] - 70, q[1] - 20, 170, 170); } }
    },
  },
  gusB: {
    spots() { const g = rectOf('gusB', 'g' + X.dir), fi = pt('gusB', 'finger')[X.dir], d = B('gusB', 'door'); return [{ id: 'finger', label: 'Gus’s finger', c: fi, r: 88, act: i => i ? gusItem(i) : pull() }, { id: 'gus', label: 'Gus the zombie', b: grow(g, 8), act: i => i ? gusItem(i) : gusTap() }, { id: 'doorlink', label: 'Door', b: [d[0] + 20, d[1], PW, d[3]], act: i => i ? wrong(i) : go('door') }]; },
    enter() { X.dir = 1; },
    draw() {
      pic('gusB'); if (F().fire) glow('gusB__glow', .85 + .1 * Math.sin(T * 8)); const q = pt('gusB', 'feet'); cx.save(); cx.globalAlpha *= .4; cx.fillStyle = '#1c0f33'; cx.beginPath(); cx.ellipse(q[0], q[1], 105, 36, 0, 0, 7); cx.fill(); cx.restore();
      const full = F().drunk, sh = X.strain ? 9 : full ? 2.4 : 0, w = full ? 1 + .03 * Math.sin(T * 9) : 1; if (full) { const h = pt('gusB', 'head'); cx.save(); cx.globalCompositeOperation = 'lighter'; cx.globalAlpha *= .4 + .15 * Math.sin(T * 5); cx.drawImage(LIME, h[0] - 330, h[1] - 120, 660, 760); cx.restore(); }
      spr('gusB', (X.strain ? 's' : 'g') + X.dir, { dx: (Math.random() - .5) * sh, sx: w, sy: 2 - w + Math.sin(T * 2) * .006 + (X.hop || 0) * .06, dy: -(X.hop || 0) * 40 }); X.hop = Math.max(0, (X.hop || 0) - .08);
      if (full && !busy) { const p = pt('gusB', 'finger')[X.dir], r = 60 + 10 * Math.sin(T * 6); cx.save(); cx.strokeStyle = '#fff3a8'; cx.lineWidth = 7; cx.globalAlpha *= .85; cx.beginPath(); cx.arc(p[0], p[1], r, 0, 7); cx.stroke(); cx.restore(); }
      if (F().fed && !full && !busy && Math.floor(T * 60) % 420 === 200) bumToot(5, 120);
    },
  },
};
const xywh = (v, n) => { const b = rectOf(v, n); return [b[0], b[1], b[2] - b[0], b[3] - b[1]]; };
const HOTS = ['255,70,60', '255,150,40', '255,225,50', '90,230,70', '70,170,255', '180,90,255'].map(c => { const e = document.createElement('canvas'); e.width = e.height = 128; const g = e.getContext('2d'), r = g.createRadialGradient(64, 64, 0, 64, 64, 64); r.addColorStop(0, `rgba(${c},1)`); r.addColorStop(.4, `rgba(${c},.5)`); r.addColorStop(1, `rgba(${c},0)`); g.fillStyle = r; g.fillRect(0, 0, 128, 128); return e; });

// ---------- small drawings
function icon(k, x, y, s) {
  cx.save(); cx.translate(x, y); cx.scale(s / 50, s / 50); cx.fillStyle = '#3a2350'; cx.beginPath();
  if (k === 'bat') { cx.moveTo(0, 14); cx.quadraticCurveTo(-10, 4, -16, 14); cx.quadraticCurveTo(-28, 2, -46, 8); cx.quadraticCurveTo(-42, -18, -22, -18); cx.quadraticCurveTo(-12, -16, -9, -8); cx.lineTo(-8, -22); cx.lineTo(-2, -14); cx.lineTo(2, -14); cx.lineTo(8, -22); cx.lineTo(9, -8); cx.quadraticCurveTo(12, -16, 22, -18); cx.quadraticCurveTo(42, -18, 46, 8); cx.quadraticCurveTo(28, 2, 16, 14); cx.quadraticCurveTo(10, 4, 0, 14); cx.fill(); }
  if (k === 'pumpkin') { for (const [a, b] of [[-17, 17], [17, 17], [0, 16]]) { cx.beginPath(); cx.ellipse(a, 6, b, 24, 0, 0, 7); cx.fill(); } cx.fillRect(-4, -32, 8, 16); cx.fillStyle = '#f3e3c3'; cx.beginPath(); cx.moveTo(-18, 4); cx.lineTo(-6, 4); cx.lineTo(-12, -7); cx.moveTo(18, 4); cx.lineTo(6, 4); cx.lineTo(12, -7); cx.moveTo(-18, 12); cx.quadraticCurveTo(0, 30, 18, 12); cx.quadraticCurveTo(0, 20, -18, 12); cx.fill(); }
  if (k === 'candle') { cx.fillRect(-11, -8, 22, 38); cx.fillRect(-22, 26, 44, 8); cx.beginPath(); cx.moveTo(0, -38); cx.quadraticCurveTo(14, -20, 0, -11); cx.quadraticCurveTo(-14, -20, 0, -38); cx.fill(); }
  cx.restore();
}
function hands(g, x, y, r, h, m, rough) {
  const one = (a, len, w, col) => { g.save(); g.translate(x, y); g.rotate(a); if (!rough) { g.shadowColor = 'rgba(40,20,60,.45)'; g.shadowBlur = 14; g.shadowOffsetY = 8; } g.fillStyle = col; g.beginPath(); g.moveTo(-w * .5, w); g.lineTo(-w * .5, -len * .72); g.lineTo(-w * 1.35, -len * .72); g.lineTo(0, -len); g.lineTo(w * 1.35, -len * .72); g.lineTo(w * .5, -len * .72); g.lineTo(w * .5, w); g.closePath(); g.fill(); g.restore(); };
  one((h % 12) * Math.PI / 6, r * .52, r * .085, rough || '#7a2f8f'); if (m != null) one((m % 12) * Math.PI / 6, r * .84, r * .06, rough ? '#e0662a' : '#d88a1e');
  g.fillStyle = rough || '#e2a93b'; g.beginPath(); g.arc(x, y, r * .07, 0, 7); g.fill();
}
const DIP = [0, 1, 4, 7, 8, 5, 4];
function dipper(b, col, w, a) { const X0 = b[0] + (b[2] - b[0]) * .24, Y0 = b[1] + (b[3] - b[1]) * .24, dx = (b[2] - b[0]) * .26, dy = (b[3] - b[1]) * .25, p = i => [X0 + (i % 3) * dx, Y0 + (i / 3 | 0) * dy]; cx.save(); cx.globalAlpha *= a; cx.strokeStyle = cx.fillStyle = col; cx.lineWidth = w; cx.lineCap = cx.lineJoin = 'round'; cx.beginPath(); DIP.forEach((i, k) => cx[k ? 'lineTo' : 'moveTo'](...p(i))); cx.stroke(); for (const i of new Set(DIP)) { starPath(cx, ...p(i), w * 2.6, .1 * i); cx.fill(); } cx.restore(); }
const STARS = Array.from({ length: 34 }, () => [Math.random(), Math.random(), R(1.5, 4), R(0, 6)]);
function sky(b) {
  const [x0, y0, x1, y1] = b, w = x1 - x0, h = y1 - y0; cx.save(); cx.beginPath(); cx.rect(x0 + 6, y0 + 6, w - 12, h - 12); cx.clip();
  const g = cx.createLinearGradient(0, y0, 0, y1); g.addColorStop(0, 'rgba(34,24,92,.75)'); g.addColorStop(1, 'rgba(90,60,150,.55)'); cx.fillStyle = g; cx.fillRect(x0, y0, w, h);
  for (const [a, c, r, k] of STARS) { cx.globalAlpha = .35 + .35 * Math.sin(T * 1.5 + k); cx.fillStyle = '#fff'; cx.beginPath(); cx.arc(x0 + a * w, y0 + c * h, r, 0, 7); cx.fill(); } cx.globalAlpha = 1;
  const fog = F().fog ? 1 : X.fogT; if (!fog) dipper(b, '#ffffff', 13, .05);
  if (fog) { cx.globalAlpha = .93 * fog; const q = cx.createLinearGradient(0, y0, 0, y1); q.addColorStop(0, '#a9cf58'); q.addColorStop(1, '#cbe58a'); cx.fillStyle = q; cx.fillRect(x0, y0, w, h); cx.globalAlpha = .25 * fog; for (let i = 0; i < 7; i++) cx.drawImage(PUFF, x0 + w * ((i * .37 + T * .012) % 1.3) - 160, y0 + h * ((i * .29) % 1) - 160, 320, 320); cx.globalAlpha = 1; dipper(b, '#2b2269', 24, fog); cx.globalAlpha = 1; }
  cx.fillStyle = 'rgba(74,47,69,1)'; if (!fog) { }
  cx.restore();
}
const bubble = (x, y, n) => add({ k: 'bub', x, y, r: 5, gr: R(8, 26), vy: -R(8, 26), life: R(.5, 1), c: n > 3 ? '#d8ff7a' : 'rgba(220,255,240,.8)', f: n > 3 ? 'rgba(180,240,60,.5)' : 'rgba(160,220,200,.25)' });
const steam = (x, y, green) => add({ k: green ? PUFF : SMOKE, x, y, vx: R(-14, 14), vy: -R(60, 110), r: 26, gr: 34, life: 2.4, a: green ? .5 : .28, rot: R(0, 6), vr: .4 });
const batTap = c => i => i ? wrong(i) : (sfx.bat(), add({ k: 'txt', s: 'eek!', x: c[0], y: c[1] - 60, r: 54, c: '#d9c8ff', vy: -60, life: 1.1 }));

// ---------- puzzles
function pot(i) {
  const f = F(), b = pt('fire', 'broth');
  if (i && ['bean', 'stinkcap', 'cheese'].includes(i)) {
    if (!f.fire) { sfx.no(); sel = null; bar(); return say('The cauldron is stone cold. It needs a fire first.'); }
    return run(async () => { lose(i); X.toss = { i, t: 0 }; sfx.whoosh(); await wait(620); X.toss = null; S.in.push(i); sfx.plop(); toot(b[0], b[1] - 20, { n: 10 + S.in.length * 5, power: 210 }); say(['Bloop! One in. It burps.', 'Two! It’s starting to pong.', 'All three! Phew! Now give it a good stir.'][S.in.length - 1]); });
  }
  if (i === 'jar') { if (!f.brewed) { sfx.no(); sel = null; bar(); return say(S.in.length ? 'It isn’t ready yet.' : 'You don’t want a jar of old pot water.'); } return run(async () => { lose('jar'); sfx.gulp(); await wait(500); f.potion = 1; take('potion', b[0], b[1] - 60, 'A jar of Grand Toot Potion! It’s rumbling.'); }); }
  if (i === 'log' || i === 'bellows' || i === 'ice') return under(i);
  if (i) return wrong(i);
  if (f.brewed) return say(f.potion ? 'There’s plenty left. Best leave it.' : 'The Grand Toot Potion is ready! You’ll need something to carry it in.');
  if (S.in.length === 3) return run(async () => { X.spoon = 1; sfx.stir(); S.stirs++; await wait(700); toot(b[0], b[1] - 20, { n: 12, power: 190 }, S.stirs > 2 ? 'big' : 'small'); if (S.stirs >= 3) { f.brewed = 1; await wait(300); sfx.win(); sparkle(b[0], b[1] - 40, 30, 330); say('It glows! The Grand Toot Potion is ready.'); } else say(['Stir…', 'And stir…'][S.stirs - 1] || 'Stir…'); });
  sfx.plop(); if (f.fire) toot(b[0], b[1] - 10, { n: 5, power: 120 }); say(f.fire ? (S.in.length ? `${3 - S.in.length} more to go in. The recipe book will say what.` : 'Bubbling nicely. It needs ingredients. Is there a recipe somewhere?') : 'A big friendly cauldron, full of cold water.');
}
function under(i) {
  const f = F(), p = pt('fire', 'fire'); if (['bean', 'stinkcap', 'cheese', 'jar'].includes(i)) return pot(i);
  if (i === 'log') return run(async () => { lose('log'); f.log = 1; sfx.plop(); say(S.pumps ? '' : 'The log’s in. The embers just need a puff of air.'); });
  if (i === 'bellows') {
    if (!f.log) { fart('small'); S.toots++; add({ k: SMOKE, x: p[0], y: p[1], r: 30, gr: 60, vy: -60, life: 1.2, a: .5 }); return say('Pffft! The embers glow for a second. But there’s nothing there to burn.'); }
    if (f.fire) return say('It’s burning beautifully already.');
    return run(async () => { S.pumps++; fart(S.pumps > 2 ? 'big' : 'small'); S.toots++; add({ k: SMOKE, x: p[0] + 160, y: p[1] + 10, vx: -260, r: 30, gr: 50, life: .7, a: .5 }); await wait(350); if (S.pumps >= 3) { f.fire = 1; lose('bellows'); sfx.ignite(); for (let k = 0; k < 30; k++) flames(p[0], p[1], 160, 190); cam.shake = 14; say('WHOOMPH! The rudest-sounding bellows in the world, but the fire’s lit!'); } else say(['Pfffrt! The embers glow orange. Keep going!', 'Brrrap! Nearly there!'][S.pumps - 1]); });
  }
  if (i === 'ice') {
    if (!f.fire) { sfx.no(); sel = null; bar(); return say('The fireplace is as cold as the ice is.'); }
    return run(async () => { lose('ice'); X.iceT = 1; sfx.sizzle(); say('Drip… drip… drip…'); const t0 = T; while (T - t0 < 2.4) { X.iceT = 1 - (T - t0) / 2.4 * .98; if (Math.random() < .3) { const h = pt('fire', 'hearth'); steam(h[0], h[1]); } await wait(30); } X.iceT = 0; f.melted = 1; const h = pt('fire', 'hearth'); sparkle(...h); sfx.star(); say('The ice is gone, and the key’s free!'); });
  }
  if (i) return wrong(i);
  say(f.fire ? 'Toasty! You could warm something up by this fire.' : f.log ? 'The embers are still a bit red. They need a good puff of air.' : 'The fire’s gone out, but a few embers still glow. Nothing left to burn.');
}
function bottle(i) {
  if (busy) return; const f = F(); X.puff['b' + i] = 1; const id = setInterval(() => { X.puff['b' + i] -= .1; if (X.puff['b' + i] <= 0) { X.puff['b' + i] = 0; clearInterval(id); } }, 30);
  sfx.glug(i); if (f.drawer || X.seq.includes(i)) return;
  X.seq.push(i); const k = X.seq.length - 1;
  if (ANSWERS.bottles[k] !== i) return run(async () => { await wait(350); const b = rectOf('shelf', 'bottle' + i); toot((b[0] + b[2]) / 2, b[1], { n: 12, power: 220 }); X.seq = []; say(k ? 'Blurp! The bottles burp and settle back down. Wrong order.' : 'Blurp! The bottle burps and settles back down. There must be an order to this.'); });
  if (X.seq.length === ANSWERS.bottles.length) run(async () => { await wait(450); f.drawer = 1; X.seq = []; sfx.open(); const d = B('shelf', 'drawer'); sparkle((d[0] + d[2]) / 2, d[1], 22, 260); say('The bottles hum a chord, and the toad drawer slides open!'); });
}
function dial(i) { if (busy) return; S.dial[i] = (S.dial[i] + 1) % 10; X['d' + i] = 1; sfx.dial(); save(); spots(); if (S.dial.every((d, k) => d === ANSWERS.chest[k])) run(async () => { await wait(600); if (!S.dial.every((d, k) => d === ANSWERS.chest[k])) return; F().chest = 1; sfx.open(); const b = B('chest', 'lid'); sparkle((b[0] + b[2]) / 2, (b[1] + b[3]) / 2, 26, 300); toot((b[0] + b[2]) / 2, b[3], { n: 10 }); say('Clunk! The chest pops open. It’s been holding that in for ages.'); }); }
function pane(i) {
  const b = B('window', 'pane'), c = [(b[0] + b[2]) / 2, (b[1] + b[3]) / 2];
  if (i === 'toot') return run(async () => { lose('toot'); sfx.pop(); toot(c[0], b[3] - 40, { n: 34, dy: -1, power: 420, size: 80, spread: 1, life: 2.2 }, 'big'); S.toots--; say('You let the toot out…'); const t0 = T; while (T - t0 < 1.8) { X.fogT = (T - t0) / 1.8; await wait(30); } F().fog = 1; X.fogT = 0; S.inv.push('jar'); sfx.star(); say('…and it steams up the whole window! Someone’s finger drawing shows up in the fog.', 6500); });
  if (i) return wrong(i); say(F().fog ? 'A shape made of stars and lines. It smells terrible, but it’s very clear.' : 'A starry night. Someone has drawn on the glass with a finger, but you can hardly see it. If only the window were steamed up…');
}
async function tune() { setMusic(false); for (const n of ANSWERS.tune) { X.lit = n; X.litAt = T; sfx.chime(n); await wait(n === 4 && 0 ? 700 : 520); } await wait(350); X.lit = -1; say(F().toads ? 'Tinkle, tinkle.' : 'What a pretty tune. The toads are listening very closely…'); }
function toad(i) {
  if (busy) return; toadToot(i); S.toots++; X.puff[i] = 1; const b = rectOf('music', 'toad' + i); gas((b[0] + b[2]) / 2 + (i % 3 - 1) * 60, b[3] - 40, { n: 5, dx: i % 3 - 1 || R(-.5, .5), dy: -.5, power: 150, size: 26, life: .9 });
  if (F().toads) return; X.taps.push(i); X.taps = X.taps.slice(-7);
  if (X.taps.join() === ANSWERS.tune.join()) run(async () => { await wait(700); for (let k = 0; k < 6; k++) { toadToot(k); X.puff[k] = 1; await wait(110); } S.toots += 6; F().toads = 1; sfx.open(); const d = B('music', 'drawer'); sparkle((d[0] + d[2]) / 2, d[1], 26, 280); say('The toad choir takes a bow, and their drawer pops open!'); });
  else if (X.taps.length === 1 && !S.seen.toad) { S.seen.toad = 1; say('Prrrp! Each toad toots its own note. They’re a choir!'); }
}
function snore() { if (busy) return; const n = pt('witch', 'nose'), b = pt('witch', 'bum'); sfx.snore(); add({ k: 'txt', s: 'Z', x: n[0] + 40, y: n[1] - 60, vx: 40, vy: -70, r: 60, c: '#e6dcff', life: 2.2 }); setTimeout(() => { if (view === 'witch' && !busy) { gas(...b, { n: 3, dx: 1, dy: -.2, power: 90, size: 20 }); fart('squeak'); S.toots++; } }, 1000); }
function witchTap(i) {
  if (i === 'feather') return run(async () => { const n = pt('witch', 'nose'), b = pt('witch', 'bum'), j = rectOf('witch', 'jar'); lose('feather'); X.tickle = { t: T }; sfx.cloth(); say('Tickle, tickle, tickle…'); await wait(1300); X.tickle = null; X.giggle = T + 2.6; F().jar = 1; sfx.giggle(); word('tee hee!', n[0] + 40, n[1] - 150, 70, '#ffd0ee'); await wait(1150); toot(...b, { n: 20, dx: 1, dy: -.3, power: 260, size: 46 }, 'witch'); cam.shake = 10; await wait(1300); take('jar', (j[0] + j[2]) / 2, (j[1] + j[3]) / 2, 'She giggles, toots, and lets go of the jar. Still asleep!'); });
  if (i) return wrong(i); sfx.snore(); say(F().jar ? 'Still fast asleep, with a smile on her face.' : WITCH[X.line.witch++ % 2]);
}
function gusA(i) {
  if (i === 'cauli') return run(async () => { lose('cauli'); X.eat = 1; say('“BRAAAIN!” It’s a cauliflower, Gus. “…Braaain!”'); sfx.munch(); await wait(1700); X.eat = 2; const b = pt('gusA', 'bum'); sfx.rumble(); await wait(900); toot(...b, { n: 24, dx: -1, dy: -.2, power: 300, size: 52 }, 'big'); cam.shake = 12; word('PRRRT!', b[0] - 120, b[1] - 60); await wait(1500); F().fed = 1; say('Cauliflower is VERY gassy. Gus shuffles off to stand on the rug… and he was sitting on something!', 6500); X.eat = 0; });
  if (i === 'jar') { sfx.no(); sel = null; bar(); return say('Nothing to catch yet. His tummy’s empty.'); } if (i === 'potion') return wrong(i); if (i) return wrong(i); sfx.groan(); say(GUS_HUNGRY[X.line.gus++ % 3]);
}
const BV = [[.25, -1], [-1, .15], [-.2, 1], [1, -.1]];   // where his bottom points on screen
function bumToot(n, power, size = 34, kind = 'small') { const b = pt('gusB', 'bum')[X.dir], [dx, dy] = BV[X.dir]; toot(...b, { n, dx, dy, power, size, spread: .45 }, kind); }
function gusTap() { X.hop = 1; X.dir = (X.dir + 1) % 4; sfx.cloth(); spots(); if (F().drunk) say(['Gus turns around, glowing gently.', '“Gus… ready…”', 'Hmm. Now he’s aiming at you.', '“Gus… hold it in…”'][X.dir], 1800); else { sfx.groan(); say(GUS_FED[X.line.gus++ % 3]); } }
function gusItem(i) {
  if (i === 'jar') { if (F().fog) { sfx.no(); sel = null; bar(); return say('You’ve done that once. Once was plenty.'); } return run(async () => { lose('jar'); X.strain = 1; say('You hold out the jar and wait…'); await wait(700); X.strain = 0; bumToot(12, 160, 34, 'small'); await wait(700); F().gotToot = 1; const b = pt('gusB', 'bum')[X.dir]; take('toot', ...b, 'Pop! One zombie toot, freshly bottled.'); }); }
  if (i === 'potion') return run(async () => { lose('potion'); say('Glug, glug, glug…'); sfx.gulp(); await wait(1200); F().drunk = 1; sfx.rumble(); cam.shake = 9; await wait(700); say('Uh-oh. Gus is fully loaded! Tap him to turn him. Pull his finger when he’s pointing the right way.', 8000); });
  wrong(i);
}
function pull() {
  if (!F().drunk) { X.strain = 1; setTimeout(() => { X.strain = 0; bumToot(9, 170); }, 260); return say(['You pull his finger. Pffft! Works every time.', 'Prrrp! Gus looks very proud.', 'Classic.'][Math.random() * 3 | 0]); }
  if (X.dir === 3) return finale();
  return run(async () => { X.strain = 1; sfx.rumble(); await wait(900); X.strain = 0; cam.shake = 26; bumToot(46, 620, 84, 'big'); if (X.dir === 2) for (let k = 0; k < 30; k++) add({ k: k % 2 ? PUFF : PUFF2, x: R(100, PW - 100), y: R(500, PH), r: 90, gr: 260, life: R(1.2, 2.2), t: -R(.1, .5), rot: R(0, 6), a: .95 }); word('BRAAAP!', 540, 420, 130); await wait(1500); say(['It rattles the whole fireplace. The bat is not pleased. Wrong way, Gus!', 'The kitchen will never be the same. Wrong way, Gus!', 'Right in your face! Wrong way, Gus!'][X.dir] + ' Luckily there’s plenty more in there.', 5000); });
}
const honk = () => { X.doorFace = 'awake'; X.doorT = T + 2; const n = pt('door', 'nose'); fart('squeak'); S.toots++; gas(n[0], n[1] + 40, { n: 5, dy: 1, power: 120, size: 24 }); say('Honk! “Do you MIND?”'); };
function doorTalk() { X.doorFace = 'awake'; X.doorT = T + 4.5; sfx.talk(8); F().met = 1; say('“' + DOOR[X.line.door++ % DOOR.length] + '”', 6500); }
function doorItem(i) { const t = { potion: '“From a jar? Ha! It has to be fresh, from a professional.”', toot: '“Aww. A baby one. I’ve sniffed daisies worse than that.”', cheese: '“Hmm. A bit cheesy. Next!”', stinkcap: '“Socks. Seen it. Smelled it.”', feather: '“Ha! Haha! Stop that!”', key: '“Do you see a keyhole? I’m a NOSE door.”' }[i]; if (!t) return wrong(i); X.doorFace = 'awake'; X.doorT = T + 4; sfx.talk(6); sel = null; bar(); say(t); }
function clockHand() { lose('hand'); F().hand = 1; sfx.dial(); sparkle(...pt('clock', 'c')); save(); spots(); say('The long hand clicks into place. Now you can drag both hands.'); }
function finale() {
  run(async () => {
    hush(); setMusic(false); X.strain = 1; sfx.rumble(); say('“Gus… can’t… hold it…”', 2500); let t0 = T; while (T - t0 < 1.7) { cam.shake = 4 + (T - t0) * 9; await wait(30); }
    fart('grand'); S.toots++; const b = pt('gusB', 'bum')[3]; t0 = T; word('PRRRRRT!', 560, 420, 150);
    while (T - t0 < 2.4) { cam.shake = 34; gas(b[0], b[1], { n: 5, dx: 1, dy: -.12, power: 1000, size: 90, spread: .28, life: 1.6 }); await wait(30); }
    X.strain = 0; await go('door', true); X.doorFace = 'yuck'; X.doorT = T + 99; const n = pt('door', 'nose'); t0 = T; say('“Not… the… CAULIFLOWER…!”', 3000);
    while (T - t0 < 2) { cam.shake = 24; gas(-60, 900 + R(-200, 200), { n: 4, dx: 1, dy: -.15, power: 1100, size: 100, spread: .35, life: 1.4 }); await wait(30); }
    sfx.crack(); X.flash = 1; cam.shake = 60; F().won = 1; F().potion = 1; X.end = { t: T, tail: 0 }; clearP(); sel = null; S.inv = []; view = 'out'; X.doorT = 0; chrome(); save(true); gasOut(40);
    await wait(900); toot(...pt('out', 'chimney'), { n: 16, dy: -1, power: 260, size: 44 }, 'small'); await wait(900); sfx.giggle(); await wait(1500); sfx.win(); setMusic(true); winCard();
  });
}
const gasOut = n => { const d = pt('out', 'door'); gas(d[0], d[1], { n, dx: .9, dy: .1, power: 620, size: 80, spread: .5, life: 2.6 }); };
function winCard() {
  const m = Math.floor(S.secs / 60), s = Math.floor(S.secs % 60); $('win').innerHTML = `<h1>You escaped!</h1><p>The Door has fainted. Madam Mildew is thrilled: “THAT’S my apprentice!”</p><dl><div><dt>Time</dt><dd>${m}:${String(s).padStart(2, '0')}</dd></div><div><dt>Toots tooted</dt><dd>${S.toots}</dd></div><div><dt>Hints</dt><dd>${S.hints}</dd></div></dl><p class="tip">Tap the hut. Go on.</p><button id="again">Play again</button>`; $('win').classList.add('on'); fit(); spots(); $('again').onclick = () => { sfx.tap(); start(true); };
}

// ---------- moving around
function chrome() { const over = view[0] === 'o' && view !== 'out'; document.body.dataset.v = view === 'title' ? 'title' : view === 'out' ? 'out' : over ? 'room' : 'close'; fit(); spots(); bar(); }
function go(to, quick) {
  return new Promise(ok => {
    if (trans || spin) return ok(); hush(); X.seq = []; X.taps = []; X.done = []; X.bad = 0; X.drag = null; const from = view, room = /^o\d$/;
    let zc = [PW / 2, PH / 2]; const z = Object.keys(M('o' + az).rect).find(k => (Z().find(q => q[0] === k) || [])[2] === (room.test(to) ? from : to) || k === (room.test(to) ? from : to));
    if (z && (room.test(to) || room.test(from))) { const b = M('o' + az).rect[z]; zc = [(b[0] + b[2]) / 2, (b[1] + b[3]) / 2]; }
    if (!room.test(to) && room.test(from)) sfx.whoosh(); clearP(); trans = { from, to, t: 0, d: reduced ? .01 : quick ? .25 : .38, zc, out: room.test(to), ok }; view = to; if (VIEWS[to] && VIEWS[to].enter) VIEWS[to].enter(); chrome(); setMusic(to !== 'music');
  });
}
const back = () => { if (busy || trans) return; if (view === 'box' && X.via === 'window') { X.via = 0; return go('window'); } if (VIEWS[view]) { sfx.tap(); sel = null; go('o' + az); } };
function turn(d) { if (busy || trans || spin || !/^o\d$/.test(view)) return; sfx.whoosh(); spin = { p: az * 8, to: az * 8 + d * 8 }; }

// ---------- hot spots: big, forgiving, and real buttons for keyboards and VoiceOver
let HS = [];
function spots() {
  if (view === 'title') HS = []; else if (view === 'out') HS = [{ id: 'hut', label: 'The hut', b: [120, 260, 960, 1150], act: () => { if (busy && !F().won) return; X.end.hop = 1; const c = Math.random() < .5; toot(...pt('out', c ? 'chimney' : 'door'), { n: 14, dx: c ? 0 : .9, dy: c ? -1 : 0, power: 300, size: 50 }, Math.random() < .25 ? 'big' : 'small'); } }];
  else if (view[0] === 'o') { const t = tapMap(view, F().fed); HS = Z().filter(z => t.at[z[0]]).map(([k, label, v]) => ({ id: k, label, b: t.at[k].b, at: t.at[k].c, act: () => k === 'book' ? book() : go(v || k) })); }
  else HS = VIEWS[view].spots();
  const L = $('hot'); L.textContent = '';
  for (const h of HS) { const b = h.b || [h.c[0] - h.r, h.c[1] - h.r, h.c[0] + h.r, h.c[1] + h.r]; h.box = b; const e = document.createElement('button'), [x, y] = toCss(b[0], b[1]); e.style.cssText = `left:${x}px;top:${y}px;width:${(b[2] - b[0]) * cam.s}px;height:${(b[3] - b[1]) * cam.s}px`; e.setAttribute('aria-label', h.label); e.dataset.id = h.id; e.onclick = ev => { if (ev.detail === 0) { unlock(); fire(h); } }; L.append(e); }
}
function fire(h) { if (busy || trans || spin) return; hush(); h.act(sel); }
// In the room view, what you tap is what you see: art/bake.py shot a ray through every spot to find out what is there.
const maps = {};
function tapMap(v, fed) {
  const id = v + (fed ? 'b' : 'a'); if (maps[id]) return maps[id];
  const { step, names, runs } = M(v)[fed ? 'tap2' : 'tap'], w = Math.floor(PW / step), h = Math.floor(PH / step), g = new Uint8Array(w * h), at = {}; let n = 0;
  for (let i = 0; i < runs.length; i += 2) { g.fill(runs[i], n, n + runs[i + 1]); n += runs[i + 1]; }
  names.forEach((z, k) => { const c = []; for (let i = 0; i < g.length; i++) if (g[i] === k + 1) c.push([(i % w + .5) * step, (Math.floor(i / w) + .5) * step]); if (c.length < 5) return; const mx = c.reduce((a, p) => a + p[0], 0) / c.length, my = c.reduce((a, p) => a + p[1], 0) / c.length, xs = c.map(p => p[0]), ys = c.map(p => p[1]); at[z] = { b: [Math.min(...xs) - step, Math.min(...ys) - step, Math.max(...xs) + step, Math.max(...ys) + step], c: c.reduce((a, p) => Math.hypot(p[0] - mx, p[1] - my) < Math.hypot(a[0] - mx, a[1] - my) ? p : a) }; });
  return maps[id] = { step, w, h, g, names, at };
}
function pickRoom(x, y) {
  const t = tapMap(view, F().fed), r = Math.ceil(24 / cam.s / t.step), cx0 = Math.floor(x / t.step), cy0 = Math.floor(y / t.step); let best = null, bd = 1e9;
  for (let j = -r; j <= r; j++) for (let i = -r; i <= r; i++) { const a = cx0 + i, b = cy0 + j; if (a < 0 || b < 0 || a >= t.w || b >= t.h) continue; const k = t.g[b * t.w + a]; if (!k) continue; const d = Math.hypot(i, j); if (d < bd && d <= r) { const h = HS.find(q => q.id === t.names[k - 1]); if (h) { bd = d; best = h; } } }
  return best;
}
function pick(x, y) {
  if (view[0] === 'o' && view !== 'out') return pickRoom(x, y);
  let best = null, bs = 1e9; const near = 26 / cam.s;
  for (const h of HS) { const b = h.box, dx = Math.max(b[0] - x, 0, x - b[2]), dy = Math.max(b[1] - y, 0, y - b[3]), d = Math.hypot(dx, dy); if (d > near) continue; const c = [(b[0] + b[2]) / 2, (b[1] + b[3]) / 2], area = Math.sqrt((b[2] - b[0]) * (b[3] - b[1])); const s = d * 8 + area + (h.c && d === 0 ? -60 : 0) + Math.hypot(x - c[0], y - c[1]) * .35; if (s < bs) { bs = s; best = h; } }
  return best;
}
// ---------- touch and mouse
const stageEl = $('stage'); let G = null;
const near = (L, p, r) => { let b = -1, bd = r; L.forEach((q, i) => { const d = Math.hypot(q[0] - p[0], q[1] - p[1]); if (d < bd) { bd = d; b = i; } }); return b; };
stageEl.addEventListener('pointerdown', e => {
  if (G || (e.button && e.pointerType === 'mouse')) return; unlock(); const p = toPic(e.clientX, e.clientY); G = { id: e.pointerId, x: e.clientX, y: e.clientY, t: performance.now(), p, mv: 0 }; try { stageEl.setPointerCapture(e.pointerId); } catch { }
  if (busy || trans) return;
  if (view === 'box' && !F().star && !sel) { const i = near(pt('box', 'stud'), p, 95); if (i >= 0) { if (X.bad) { X.bad = 0; X.done = []; } X.drag = { k: 'star', last: i, p }; sfx.star(); } }
  if (view === 'clock' && F().hand && !F().clock && !sel) { const c = pt('clock', 'c'), r = Math.abs(pt('clock', 'r')[1] - c[1]), d = Math.hypot(p[0] - c[0], p[1] - c[1]); if (d < r * 1.25) { const a = ang(p, c), [h, m] = S.hands, dh = adist(a, h), dm = adist(a, m), hourTip = d < r * .5 ? .0 : 1.2; X.drag = { k: 'hand', w: dh + hourTip * .6 < dm || (dm > 2.2 && dh < 1.2) ? 0 : 1 }; if (dm > 2.5 && dh > 2.5) X.drag.w = d < r * .5 ? 0 : 1; X.hv = S.hands.slice(); } }
});
const ang = (p, c) => { let a = Math.atan2(p[0] - c[0], c[1] - p[1]) / Math.PI * 6; return a < 0 ? a + 12 : a; }, adist = (a, b) => { const d = Math.abs(a - b) % 12; return Math.min(d, 12 - d); };
const ek = (a, b) => a < b ? `${a}${b}` : `${b}${a}`;
stageEl.addEventListener('pointermove', e => {
  if (!G || e.pointerId !== G.id) return; const dx = e.clientX - G.x, dy = e.clientY - G.y; G.mv = Math.max(G.mv, Math.hypot(dx, dy)); const p = toPic(e.clientX, e.clientY);
  if (X.drag && X.drag.k === 'star') { X.drag.p = p; const s = pt('box', 'stud'), i = near(s, p, 70); if (i >= 0 && i !== X.drag.last) { const k = ek(X.drag.last, i); if (!X.done.includes(k)) X.done.push(k); X.drag.last = i; sfx.star(); } return; }
  if (X.drag && X.drag.k === 'hand') { if (G.mv < 4) return; const c = pt('clock', 'c'), a = ang(p, c), old = Math.round(X.hv[X.drag.w]) % 12; X.hv[X.drag.w] = a; if (Math.round(a) % 12 !== old) sfx.tick(); return; }
  if (/^o\d$/.test(view) && !busy && !trans && (!spin || spin.live) && G.mv > 9) spin = { live: 1, p: az * 8 - dx / Math.min(cam.w, 620) * 13 };
});
function up(e) {
  if (!G || e.pointerId !== G.id) return; const g = G; G = null;
  if (X.drag && X.drag.k === 'star') { const moved = X.done.length; X.drag = null; if (moved) return starCheck(); }
  if (X.drag && X.drag.k === 'hand') { const w = X.drag.w; X.drag = null; if (g.mv >= 4) { const v = Math.round(X.hv[w]) % 12 || 12; S.hands[w] = v; X.hv = null; sfx.dial(); save(); return clockCheck(); } X.hv = null; }
  if (spin && spin.live) { const v = (e.clientX - g.x) / Math.max(1, performance.now() - g.t), q = az * 8; let to = Math.round(spin.p / 8) * 8; if (to === q && Math.abs(v) > .25 && Math.abs(spin.p - q) > .6) to = q + (v < 0 ? 8 : -8); spin = { p: spin.p, to }; return; }
  if (e.type === 'pointercancel' || g.mv > 14 || busy || trans || spin) return;
  const p = toPic(e.clientX, e.clientY), h = pick(...p); if (h) return fire(h);
  if (VIEWS[view] && (p[1] < 0 || p[1] > PH || p[0] < 0 || p[0] > PW)) return back(); if (sel) { sel = null; bar(); } else if (VIEWS[view]) hush();
}
stageEl.addEventListener('pointerup', up); stageEl.addEventListener('pointercancel', up);
function starCheck() { const want = ANSWERS.stars.slice().sort().join(), have = X.done.slice().sort().join(); if (have === want) return run(async () => { sfx.open(); await wait(700); F().star = 1; X.done = []; const b = B('box', 'lid'); sparkle((b[0] + b[2]) / 2, (b[1] + b[3]) / 2, 28, 340); say('The stars glow, and the box springs open!'); }); if (X.done.some(k => !ANSWERS.stars.includes(k)) || X.done.length >= 6) { X.bad = 1; X.fade = 1.4; sfx.no(); say(F().fog ? 'Not quite. Look at the window again.' : 'The lines fade away. You need to know what to draw.'); } else say('Good so far… keep going.', 1500); }
function clockCheck() { if (S.hands[0] === ANSWERS.clock[0] && S.hands[1] === ANSWERS.clock[1]) run(async () => { await wait(450); F().clock = 1; sfx.cuckoo(); const h = B('clock', 'hatch'); await wait(500); sparkle((h[0] + h[2]) / 2, (h[1] + h[3]) / 2, 24, 260); toot((h[0] + h[2]) / 2, h[3], { n: 6, size: 24 }, 'squeak'); say('Cuck-toot! A mouse pops out with a very smelly cheese.'); }); }
addEventListener('keydown', e => { if (e.key === 'Escape') { if ($('veil').classList.contains('on')) closeBox(); else back(); } if (/^o\d$/.test(view) && !$('veil').classList.contains('on')) { if (e.key === 'ArrowLeft') turn(-1); if (e.key === 'ArrowRight') turn(1); } });
for (const ev of ['gesturestart', 'dblclick', 'contextmenu', 'selectstart']) document.addEventListener(ev, e => e.preventDefault(), { passive: false });
document.addEventListener('touchmove', e => { if (!e.target.closest('#bar, #boxin')) e.preventDefault(); }, { passive: false });

// ---------- drawing the room and the outside
function drawRoom(i, dt) {
  const v = 'o' + i, f = F(), m = M(v), sw = (n, on) => on && m.swap[n] && pic(`${v}__${n}`, ...xywh(v, n)); pic(v);
  sw('chest', f.chest); sw('basket', f.blanket); sw('drawer', f.drawer); sw('cup', f.cup); sw('box', f.star); sw('clock', f.clock); sw('music', f.toads); sw('jar', f.jar);
  if (f.fed) { const n = S.got.halfB ? 'gone' : 'gus'; sw(f.jar && m.swap[n + 'j'] ? n + 'j' : n, 1); } sw('ice', S.got.ice);
  if (f.fire) { glow(v + (f.fed ? '__glow2' : '__glow'), (m.vis.N ? .9 : .5) * (1 + .1 * Math.sin(T * 7) + .06 * Math.sin(T * 17))); if (m.vis.N) { const p = m.pt.fire; if (Math.random() < .5) flames(p[0], p[1], 26, 34); if (Math.random() < .06) { const b = m.pt.broth; add({ k: f.brewed ? PUFF : SMOKE, x: b[0], y: b[1] - 10, vy: -50, vx: R(-8, 8), r: 8, gr: 14, life: 2, a: .5 }); } } }
  const show = [m.vis.N, m.vis.N, m.vis.N, 1, 1]; m.pt.flames.forEach((q, k) => show[k] && candleGlow(...q, T, k, 46));
  const n = Math.floor(T * 60); if (n % 130 === 0) add({ k: 'txt', s: 'z', x: m.pt.witch[0] + 14, y: m.pt.witch[1] - 10, vx: 14, vy: -34, r: 34, c: '#e6dcff', life: 2 });
  if (f.fed && n % 400 === 90) gas(...m.pt.bum, { n: 4, power: 50, size: 14, dx: 0, dy: -1 });
  if (X.show > T || (!S.seen.tap && T - X.t0 > 2.5)) { const a = .5 + .5 * Math.sin(T * 6); for (const h of HS) { if (!h.at) continue; const b = [...h.at, ...h.at]; cx.save(); cx.globalAlpha *= .35 + .55 * a; cx.fillStyle = '#fff3a8'; cx.strokeStyle = '#3a2350'; cx.lineWidth = 5; starPath(cx, (b[0] + b[2]) / 2, (b[1] + b[3]) / 2, 20 + 6 * a, T); cx.stroke(); cx.fill(); cx.restore(); } }
}
function drawOut() {
  const e = X.end || { hop: 0 }; e.hop = Math.max(0, (e.hop || 0) - .035); const h = Math.sin(e.hop * Math.PI) * 34, won = view === 'out', bob = Math.sin(T * 1.1) * 5; cx.save(); cx.translate(0, -h + bob); const sq = 1 + (h ? .02 : 0); pic('out'); if (won) pic('out__open', ...xywh('out', 'open')); cx.restore();
  if (Math.random() < .03) { const c = pt('out', 'chimney'); add({ k: PUFF, x: c[0] + R(-10, 10), y: c[1], vy: -80, vx: 26, r: 18, gr: 24, life: 2.8, a: .75, rot: R(0, 6) }); }
  if (won) {
    if (Math.random() < (T - e.t < 4 ? .12 : .035)) gasOut(1); const y = pt('out', 'yard'), t = T - e.t, u = Math.min(1, Math.max(0, (t - 1.3) / 2.2)), d = pt('out', 'door'), gx = d[0] + (y[0] - 60 - d[0]) * u, gy = d[1] + 60 + (y[1] + 30 - d[1] - 60) * u, i = img.gusB__g0, k = (.4 + .32 * u) * i.width * .62;
    if (u > 0) { cx.save(); cx.globalAlpha *= Math.min(1, u * 6); cx.translate(gx, gy); cx.rotate(Math.sin(t * 10) * .06 * (u < 1 ? 1 : 0)); const kh = k * i.height / i.width; cx.drawImage(i, -k / 2, -kh - (u < 1 ? Math.abs(Math.sin(t * 10)) * 12 : 0), k, kh); cx.restore(); }
    if (t > 1.6) { const a = (t - 1.6) * .85, x = 540 + Math.cos(a - 2.6) * 620, z = Math.sin(a - 2.6), yy = 300 + Math.sin(a * 2.1) * 46 + z * 60, s = .74 + z * .2, w = 520 * s, fl = Math.sin(a - 2.6) > 0 ? -1 : 1; cx.save(); cx.translate(x, yy); cx.scale(fl, 1); cx.rotate(Math.sin(a * 3) * .08); cx.drawImage(img.fly, -w / 2, -w * .69, w, w * 1500 / 1080); cx.restore(); if (Math.random() < .3) add({ k: PUFF, x: x - fl * w * .45, y: yy + 10, r: 14, gr: 30, life: 1.3, vx: -fl * 40, vy: 10, a: .7, rot: R(0, 6) }); }
  }
}
const SK = Array.from({ length: 90 }, () => [Math.random(), Math.random() ** 1.4, R(.5, 1.7), R(0, 6)]), BATS = Array.from({ length: 5 }, (_, i) => [i * .23, .1 + i * .045, R(.03, .05), R(0, 6)]);
let skyC;
function backdrop() {
  const w = cam.w, h = cam.h, k = cam.dpr; cx.setTransform(k, 0, 0, k, 0, 0); if (!skyC || skyC.w !== w || skyC.h !== h) { skyC = cx.createLinearGradient(0, 0, 0, h); skyC.w = w; skyC.h = h; skyC.addColorStop(0, '#1a1140'); skyC.addColorStop(.5, '#43246f'); skyC.addColorStop(1, '#241238'); } cx.fillStyle = skyC; cx.fillRect(0, 0, w, h);
  for (const [a, b, r, p] of SK) { cx.globalAlpha = .4 + .4 * Math.sin(T * 1.3 + p); cx.fillStyle = '#fff4d6'; cx.beginPath(); cx.arc(a * w, b * h * .75, r, 0, 7); cx.fill(); }
  cx.globalAlpha = 1; const mr = Math.min(w * .17, h * .11), mx = Math.min(w * .8, w / 2 + h * .42), my = view === 'title' || w > h ? h * .27 : Math.max(h * .16, 120); cx.drawImage(PALE, mx - mr * 2.6, my - mr * 2.6, mr * 5.2, mr * 5.2); cx.fillStyle = '#f7efc9'; cx.beginPath(); cx.arc(mx, my, mr, 0, 7); cx.fill(); cx.fillStyle = 'rgba(214,200,150,.5)'; for (const [a, b, r] of [[-.35, -.2, .2], [.3, .25, .26], [.1, -.45, .12], [-.2, .45, .14]]) { cx.beginPath(); cx.arc(mx + a * mr, my + b * mr, r * mr, 0, 7); cx.fill(); }
  cx.fillStyle = '#1b0f36'; for (const [o, y, s, p] of BATS) { const x = ((o + T * s * .5) % 1.2 - .1) * w, yy = y * h + Math.sin(T * 1.6 + p) * 14 + h * .03, f = Math.sin(T * 11 + p) * 5, z = Math.min(w, 700) * .014; cx.beginPath(); cx.moveTo(x, yy + z * .5); cx.quadraticCurveTo(x - z, yy - z * .3, x - z * 2.4, yy - f); cx.quadraticCurveTo(x - z * 1.2, yy - z * 1.2 - f * .3, x, yy - z * .5); cx.quadraticCurveTo(x + z * 1.2, yy - z * 1.2 - f * .3, x + z * 2.4, yy - f); cx.quadraticCurveTo(x + z, yy - z * .3, x, yy + z * .5); cx.fill(); }
}
function drawView(v, dt) {
  if (v === 'title' || v === 'out') return drawOut(); if (v[0] === 'o') return drawRoom(+v[1], dt);
  cx.save(); cx.beginPath(); cx.roundRect ? cx.roundRect(0, 0, PW, PH, 46) : cx.rect(0, 0, PW, PH); cx.clip(); VIEWS[v].draw(dt);
  if (X.toss && v === 'fire') { const b = pt('fire', 'broth'), u = X.toss.t = Math.min(1, X.toss.t + dt / .6), x = 540 + (b[0] - 540) * u, y = PH + (b[1] - PH) * u - Math.sin(u * Math.PI) * 420, s = 260 - 150 * u; cx.save(); cx.translate(x, y); cx.rotate(u * 6); cx.drawImage(img['item_' + X.toss.i], -s / 2, -s / 2, s, s); cx.restore(); }
  if (X.tickle && v === 'witch') { const n = pt('witch', 'nose'), t = T - X.tickle.t; cx.save(); cx.translate(n[0] + 20 + Math.sin(t * 17) * 46, n[1] + 70); cx.rotate(-.5 + Math.sin(t * 17) * .22); cx.drawImage(img.item_feather, -130, -150, 260, 260); cx.restore(); }
  cx.restore();
}
let last = 0;
function frame(now) {
  requestAnimationFrame(frame); const dt = Math.min(.05, (now - last) / 1000 || .016); last = now; T += dt; if (document.hidden) return;
  if (view !== 'title' && !F().won) S.secs += dt; cam.shake = Math.max(0, cam.shake * .9 - .2); X.spoon = Math.max(0, X.spoon - dt * 1.3); stepP(dt); backdrop();
  if (trans) { trans.t = Math.min(1, trans.t + dt / trans.d); const u = trans.t, e = u * u * (3 - 2 * u), [zx, zy] = trans.zc; const a = trans.out ? trans.to : trans.from, b = trans.out ? trans.from : trans.to, q = trans.out ? 1 - e : e; setT(1 + q * 1.5, zx, zy); cx.globalAlpha = Math.max(0, 1 - q * 1.35); drawView(a, dt); setT(.72 + .28 * q, zx, zy); cx.globalAlpha = Math.max(0, Math.min(1, q * 1.6 - .5)); drawView(b, dt); cx.globalAlpha = 1; if (u >= 1) { const ok = trans.ok; trans = null; clearP(); spots(); ok(); } }
  else if (spin) {
    if (!spin.live) { const d = spin.to - spin.p, st = Math.sign(d) * Math.min(Math.abs(d), Math.max(.12, Math.abs(d) * .16) * dt * 60 * .9); spin.p += st; if (Math.abs(spin.to - spin.p) < .05) { az = ((spin.to / 8) % 4 + 4) % 4; view = 'o' + az; spin = null; clearP(); S.seen.turn = 1; spots(); $('swipe').classList.remove('on'); } }
    setT(); if (spin) { const i = ((Math.round(spin.p) % 32) + 32) % 32; i % 8 ? pic(`spin${i >> 3}${i % 8}`) : drawRoom(i / 8, dt); } else drawView(view, dt);
  } else { setT(); drawView(view, dt); }
  if (!spin) { setT(); drawP(); }
  if (X.flash > 0) { cx.setTransform(1, 0, 0, 1, 0, 0); cx.fillStyle = `rgba(240,255,200,${X.flash})`; cx.fillRect(0, 0, cv.width, cv.height); X.flash -= dt * .9; }
}
function fit() {
  const cs = getComputedStyle(document.documentElement), n = k => parseFloat(cs.getPropertyValue(k)) || 0, st = $('safe').getBoundingClientRect(), close = !!VIEWS[view], title = view === 'title', tall = innerHeight > innerWidth * 1.2;
  if (view === 'out') { const c = $('win'), on = c.classList.contains('on') && tall; resize(st.top + 8, on ? c.offsetHeight + 34 : 20, 1.12, tall ? 1080 : 1240); if (!tall && c.classList.contains('on')) cam.ox -= Math.min(cam.ox, c.offsetWidth * .55); return; }
  resize(title ? st.top + innerHeight * (tall ? .2 : .1) : st.top + (tall ? 58 : 10), innerHeight - st.bottom + (title ? innerHeight * (tall ? .2 : .06) : close || view[0] === 'o' && view !== 'out' ? 84 : 20), close ? 1.05 : title || view === 'out' ? 1.12 : 1.13, close || title || view === 'out' ? PH : 1120);
}
addEventListener('resize', () => { fit(); spots(); }); addEventListener('orientationchange', () => setTimeout(() => { fit(); spots(); }, 250));
document.addEventListener('visibilitychange', () => { suspend(document.hidden); if (document.hidden && view !== 'title') save(); }); addEventListener('pagehide', () => { if (view !== 'title') save(); });

// ---------- start
function start(again) {
  if (again) { S = fresh(); hintAt = -1; save(true); } $('win').classList.remove('on'); sel = null; az = 0; X.dir = 1; X.end = null; X.t0 = T; Object.assign(X, { seq: [], taps: [], done: [], hv: null, doorT: 0, eat: 0, giggle: 0, up: {} }); closeBox();
  if (F().won) { S = fresh(); save(true); }
  go('o0').then(() => { if (!S.seen.intro) { S.seen.intro = 1; save(); intro(); } else say('Welcome back. It still smells.'); });
}
function intro() { box(`<img class="big small" src="${pics.gusicon}" alt=""><h2>Uh-oh.</h2><p>You’re the new apprentice of <b>Madam Mildew</b>, the smelliest witch in the swamp.</p><p>She’s fast asleep. Her zombie, <b>Gus</b>, is hungry. And the grumpy enchanted <b>Door</b> won’t let you out.</p><p>Look around, find things, and get out of this hut!</p><button id="ok">Let me out</button>`, '', () => { X.t0 = T; $('swipe').classList.add('on'); }); $('ok').onclick = () => { sfx.tap(); closeBox(); }; }
function menu() {
  sfx.tap(); const st = matchMedia('(display-mode: standalone)').matches || navigator.standalone;
  box(`<h2>${TITLE.replace('&', '&amp;')}</h2><p>Swipe to turn the room. Tap things to look closer. To use something you’re carrying, tap it, then tap where it goes.</p><button id="snd">${soundLabel()}</button>${view === 'title' ? '' : '<button id="restart" class="ghost">Start over</button>'}${st ? '' : '<p class="tip">On an iPhone: tap Share, then <b>Add to Home Screen</b> to play full screen.</p>'}`);
  $('snd').onclick = () => { mute(!muted()); $('snd').textContent = soundLabel(); }; const r = $('restart'); if (r) r.onclick = () => { if (r.dataset.sure) { start(true); } else { r.dataset.sure = 1; r.textContent = 'Really start over? Tap again'; } };
}
const muted = () => store('toot-mute') === '1', soundLabel = () => muted() ? 'Sound is off' : 'Sound is on', mute = m => { store('toot-mute', m ? '1' : '0'); setMuted(m); document.body.classList.toggle('muted', m); $('mute').setAttribute('aria-pressed', m); if (!m) { unlock(); setTimeout(() => fart('small'), 60); } };

function paperPics() { // crayon drawing, torn in two
  const c = document.createElement('canvas'); c.width = 640; c.height = 760; const g = c.getContext('2d'); g.fillStyle = '#fff6dc'; g.fillRect(0, 0, 640, 760); const wob = (pts, w, col) => { for (let k = 0; k < 3; k++) { g.strokeStyle = col; g.lineWidth = w; g.globalAlpha = .75; g.lineCap = g.lineJoin = 'round'; g.beginPath(); pts.forEach(([x, y], i) => g[i ? 'lineTo' : 'moveTo'](x + R(-2.5, 2.5), y + R(-2.5, 2.5))); g.stroke(); } g.globalAlpha = 1; };
  const circ = (x, y, r) => Array.from({ length: 41 }, (_, i) => [x + Math.cos(i / 40 * 6.283) * r, y + Math.sin(i / 40 * 6.283) * r]); wob([[90, 60], [550, 60], [560, 600], [80, 600], [90, 60]], 9, '#2f8f78'); wob([[70, 60], [320, 8], [570, 60]], 9, '#6b3fa0'); wob(circ(320, 300, 200), 10, '#6b3fa0');
  for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6; wob([[320 + Math.sin(a) * 170, 300 - Math.cos(a) * 170], [320 + Math.sin(a) * (i % 3 ? 184 : 150), 300 - Math.cos(a) * (i % 3 ? 184 : 150)]], i % 3 ? 7 : 11, '#3a2350'); }
  hands(g, 320, 300, 200, 7 + 1 / 6, 2, '#b03a8a'); for (let k = 0; k < 2; k++) { wob([[320, 300], [320 + Math.sin((7 + 1 / 6) * Math.PI / 6) * 95, 300 - Math.cos((7 + 1 / 6) * Math.PI / 6) * 95]], 12, '#b03a8a'); wob([[320, 300], [320 + Math.sin(Math.PI / 3) * 162, 300 - Math.cos(Math.PI / 3) * 162]], 9, '#e0662a'); }
  wob([[380, 660], [420, 640], [470, 650], [490, 690], [380, 690], [380, 660]], 8, '#8a84a8'); wob(circ(395, 640, 14), 7, '#8a84a8'); wob(circ(425, 632, 14), 7, '#8a84a8'); wob([[490, 685], [540, 660], [560, 690]], 6, '#f08aa8'); wob([[250, 695], [340, 695], [330, 650], [250, 695]], 8, '#e8a800'); wob([[190, 640], [215, 625], [200, 650], [228, 640]], 6, '#7fae2c'); g.fillStyle = '#d8413a'; g.font = '700 46px "Chalkboard SE", "Comic Sans MS", ui-rounded, sans-serif'; g.save(); g.translate(70, 716); g.rotate(-.05); g.fillText('POP!', 0, 0); g.restore();
  const edge = [[320, 0], [345, 90], [300, 170], [338, 250], [296, 330], [342, 420], [305, 520], [350, 610], [310, 690], [330, 760]];
  const half = s => { const o = document.createElement('canvas'); o.width = 640; o.height = 760; const q = o.getContext('2d'); q.beginPath(); q.moveTo(s < 0 ? 0 : 640, 0); edge.forEach(p => q.lineTo(p[0] + s * 7, p[1])); q.lineTo(s < 0 ? 0 : 640, 760); q.closePath(); q.clip(); q.drawImage(c, 0, 0); q.strokeStyle = '#d9c9a0'; q.lineWidth = 10; q.beginPath(); edge.forEach((p, i) => q[i ? 'lineTo' : 'moveTo'](p[0] + s * 7, p[1])); q.stroke(); return o.toDataURL(); };
  pics.drawing = c.toDataURL('image/jpeg', .9); pics.halfA = half(-1); pics.halfB = half(1);
}
async function boot() {
  document.title = TITLE; fit(); const items = Object.keys(ITEMS).filter(i => !/half|drawing/.test(i)), names = ['out', 'out__open', 'fly', 'icon'];
  for (const v in META) { if (v !== 'out') { names.push(v); for (const n of ['glow', 'glow2']) if (META[v][n]) names.push(`${v}__${n}`); for (const k of ['cut', 'swap']) for (const n in META[v][k] || {}) names.push(`${v}__${n}`); } } for (let q = 0; q < 4; q++) for (let j = 1; j < 8; j++) names.push(`spin${q}${j}`); for (const i of items) names.push('item_' + i);
  try { await loadAll([...new Set(names)], p => { $('load').style.setProperty('--p', p); }); } catch (e) { $('load').outerHTML = '<button id="retry">Couldn’t load everything. Try again</button>'; $('retry').onclick = () => location.reload(); return; }
  for (const i of items) pics[i] = img['item_' + i].src; pics.gusicon = img.icon.src; pics.toad = img.music__toad3.src; paperPics(); img.gusB__g0.decode && await Promise.allSettled(['o0', 'o1', 'o2', 'o3'].map(n => img[n].decode()));
  const s = load(); if (s && s.seen.intro && !s.f.won) S = s; const cont = S.seen.intro; document.body.classList.add('ready'); $('play').textContent = cont ? 'Keep going' : 'Play'; if (cont) $('new').hidden = false;
  $('play').onclick = () => { unlock(); sfx.pop(); fart('small'); setTimeout(() => start(false), 250); }; $('new').onclick = () => { unlock(); start(true); }; $('back').onclick = back; $('hint').onclick = () => { unlock(); if (!busy) { sfx.tap(); hint(hintAt < 0 ? undefined : false); } }; $('menu').onclick = $('menu2').onclick = () => { unlock(); if (!busy) menu(); }; $('mute').onclick = () => { unlock(); mute(!muted()); };
  $('left').onclick = () => { unlock(); turn(-1); }; $('right').onclick = () => { unlock(); turn(1); }; $('x').onclick = closeBox; $('veil').onclick = e => { if (e.target === $('veil')) closeBox(); }; document.body.classList.toggle('muted', muted()); setMuted(muted()); chrome();
}
requestAnimationFrame(frame); boot();
// Used by tests/ only.
window.__game = { get S() { return S; }, get view() { return view; }, get az() { return az; }, get busy() { return busy || !!trans || !!spin; }, get HS() { return HS; }, get sel() { return sel; }, X, toCss, pt, cam, go, mute: () => setMuted(true), peek(s, v) { S = { ...fresh(), ...s, seen: { intro: 1, tap: 1 } }; bar(); return go(v); } };
