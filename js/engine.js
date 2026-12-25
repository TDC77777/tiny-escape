// The engine every room runs on: saving, words, inventory, hints, moving around, taps and drawing.
// A room is one object (see rooms/hut.js and rooms/kit.js). Nothing in here knows about a particular room.
import { PW, PH, cv, cx, img, cam, META, setMeta, loadAll, resize, toPic, toCss, setT, pic, rectOf, PUFF, SMOKE, PALE, clearP, add, gas, sparkle, starPath, stepP, drawP, reduced } from './stage.js';
import { sfx, fart, belch, unlock, suspend, setMusic } from './audio.js';

export const $ = i => document.getElementById(i), R = (a, b) => a + Math.random() * (b - a), wait = ms => new Promise(r => setTimeout(r, ms));
export const store = (k, v) => { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch { return null; } };
export let room = null, view = 'title', az = 0, sel = null, busy = false, T = 0, spin = null, trans = null;
export const setSel = i => { sel = i; }, setView = v => { view = v; };

// ---------- the save: one per room
export const S = {}, F = () => S.f, has = i => S.inv.includes(i);
const fresh = r => ({ f: {}, inv: [], got: {}, toots: 0, burps: 0, hints: 0, secs: 0, seen: {}, ...(typeof r.fresh === 'function' ? r.fresh() : structuredClone(r.fresh || {})) });   // a room can deal new numbers for every game
export const key = r => r.key || 'toot-room-' + r.id;
export const setS = s => { for (const k in S) delete S[k]; Object.assign(S, s); };
export const reset = () => { setS(fresh(room)); hintAt = -1; };
// While something is playing out nothing is written, so closing the app halfway never loses an item.
export const save = force => { if (!room || (busy && force !== true)) return; store(key(room), JSON.stringify(S)); };
export const peekSave = r => { try { const s = JSON.parse(store(key(r))); return s && s.f ? { ...fresh(r), ...s } : null; } catch { return null; } };
export const best = () => { try { return JSON.parse(store('toot-best')) || {}; } catch { return {}; } };
export function record(id, secs, hints) { const b = best(), o = b[id]; if (secs > 5 && (!o || secs < o.secs)) { b[id] = { secs: Math.round(secs), hints }; store('toot-best', JSON.stringify(b)); } return b[id]; }
export const clock = s => `${Math.floor(s / 60)}:${String(Math.floor(s % 60)).padStart(2, '0')}`;

// ---------- temporary things (never saved)
export const X = {};
const calm = () => { for (const k in X) delete X[k]; Object.assign(X, { puff: {}, line: {}, prog: T, t0: T }, structuredClone(room.x || {})); };

// ---------- words
let msgT = 0;
export function say(text, ms) { const e = $('say'); e.textContent = text; e.classList.add('on'); clearTimeout(msgT); msgT = setTimeout(() => e.classList.remove('on'), ms || 2200 + text.length * 48); }
export const hush = () => { clearTimeout(msgT); $('say').classList.remove('on'); };
export const toot = (x, y, o = {}, kind = 'small') => { gas(x, y, o); fart(kind); S.toots++; if (kind !== 'grand') save(); };
export const word = (s, x, y, r = 74, c = '#d6f56b') => add({ k: 'txt', s, x, y, r, c, vy: -70, life: 1.3, rot: R(-.14, .14), gr: 16 });
/** A belch: rings of sound and a word, from a mouth at (x, y) blowing towards dx, dy. */
export function burp(x, y, { dx = -1, dy = -.1, big = 0, w } = {}) { belch(big ? 'big' : 'small'); S.burps = (S.burps || 0) + 1; for (let i = 0; i < (big ? 7 : 4); i++) add({ k: 'ring', x, y, vx: dx * (big ? 620 : 380), vy: dy * (big ? 620 : 380), r: 16, gr: big ? 260 : 130, life: big ? 1.1 : .7, t: -i * .09, c: '#ffe9a8', a: .9 }); gas(x, y, { n: big ? 14 : 5, dx, dy, power: big ? 420 : 200, size: big ? 46 : 24, life: 1.1 }); word(w || (big ? 'BUUURRRP!' : 'Burp!'), x + dx * 150, y + dy * 100 - 70, big ? 120 : 64, '#ffe08a'); if (big) cam.shake = 22; }
export const run = async fn => { if (busy) return; busy = true; try { await fn(); } finally { busy = false; save(); spots(); bar(); } };
export const step = () => { X.prog = T; document.body.classList.remove('nudge'); };

// ---------- inventory
export const pics = {};
export function bar() {
  const b = $('bar'); $('inv').classList.toggle('empty', !S.inv || !S.inv.length); if (!S.inv) return;
  const old = new Set([...b.children].map(c => c.dataset.i)); b.textContent = '';
  for (const i of S.inv) {
    const e = document.createElement('button'); e.className = 'slot' + (sel === i ? ' sel' : '') + (old.has(i) ? '' : ' new'); e.dataset.i = i; e.setAttribute('aria-label', room.items[i][0]); e.setAttribute('aria-pressed', sel === i);
    const m = document.createElement('img'); m.src = pics[i]; m.alt = ''; m.draggable = false; e.append(m); b.append(e);
    e.onclick = () => { unlock(); tapSlot(i); };
  }
  const n = $('name'); if (sel) { n.textContent = room.items[sel][0]; n.append(Object.assign(document.createElement('small'), { textContent: 'Tap where to use it, or tap it again to look' })); n.classList.add('on'); } else n.classList.remove('on');
  document.body.classList.toggle('holding', !!sel);
}
const combo = (a, b) => room.combo && a !== b && room.combo(a, b);
function tapSlot(i) {
  if (busy) return; const c = sel && combo(sel, i); if (c) { sel = null; return c(); }
  if (sel === i) { inspect(i); sel = null; } else { sel = i; sfx.tap(); }
  bar();
}
export function take(i, x, y, text) { if (has(i)) return; S.inv.push(i); S.got[i] = 1; step(); sfx.pick(); if (x != null) sparkle(x, y); bar(); save(); spots(); say(text || `You found: ${room.items[i][0]}!`); }
export function lose(i) { S.inv = S.inv.filter(x => x !== i); if (sel === i) sel = null; step(); bar(); save(); }
export const wrong = i => { sfx.no(); say(['That doesn’t go there.', 'Hmm. Nothing happens.', `The ${room.items[i][0].toLowerCase()} isn’t much help here.`][Math.random() * 3 | 0]); sel = null; bar(); };
export const nope = text => { sfx.no(); sel = null; bar(); say(text); };

// ---------- pop-up box
let boxClose = null;
export function box(html, cls = '', onClose) { const b = $('box'); b.className = cls; $('boxin').innerHTML = html; $('boxin').scrollTop = 0; $('veil').classList.add('on'); boxClose = onClose; hush(); const f = $('boxin').querySelector('button:not(.x)') || $('x'); f && f.focus({ preventScroll: true }); }
export function closeBox() { if (!$('veil').classList.contains('on')) return; $('veil').classList.remove('on'); const c = boxClose; boxClose = null; c && c(); cv.focus({ preventScroll: true }); }
export function inspect(i) {
  sfx.cloth(); const j = S.inv.find(q => combo(i, q)), paper = room.paper && room.paper.includes(i);
  box(`<img class="big${paper ? ' paper' : ''}" src="${pics[i]}" alt=""><h2>${room.items[i][0]}</h2><p>${j ? room.comboText || 'These two go together!' : room.items[i][1]}</p>${j ? '<button id="join">Put them together</button>' : ''}`);
  if (j) $('join').onclick = () => { closeBox(); sel = null; combo(i, j)(); };
}

// ---------- hints
let hintAt = -1, hintTier = 0;
export function hint(more) {
  const L = room.hints({ ...F() }), i = L.findIndex(h => !h.done && h.ready); if (i < 0) return;
  if (i !== hintAt) { hintAt = i; hintTier = 0; } else if (more) hintTier = Math.min(2, hintTier + 1);
  if (more !== false) S.hints++; save(); step();
  const t = L[i].t; box(`<img class="big small" src="${pics.hint}" alt=""><h2>Psst…</h2>${t.slice(0, hintTier + 1).map((s, k) => `<p class="${k === hintTier ? 'now' : 'was'}">${s}</p>`).join('')}${hintTier < 2 ? `<button id="more">${hintTier ? 'Just tell me' : 'Another hint'}</button>` : ''}`, 'hint', () => { X.show = T + 2.4; });
  if (hintTier < 2) $('more').onclick = () => { sfx.tap(); hint(true); };
}
export const askHint = () => { if (!busy) { sfx.tap(); hint(hintAt < 0 ? undefined : false); } };

// ---------- where things are in the pictures
export const M = v => META[v], pt = (v, n) => M(v).pt[n], B = (v, n) => M(v).rect[n], mid = b => [(b[0] + b[2]) / 2, (b[1] + b[3]) / 2];
export const grow = (b, k) => [b[0] - k, b[1] - k, b[2] + k, b[3] + k], xywh = (v, n) => { const b = rectOf(v, n); return [b[0], b[1], b[2] - b[0], b[3] - b[1]]; };

// ---------- little things rooms share
export const bubble = (x, y, n) => add({ k: 'bub', x, y, r: 5, gr: R(8, 26), vy: -R(8, 26), life: R(.5, 1), c: n > 3 ? '#d8ff7a' : 'rgba(220,255,240,.8)', f: n > 3 ? 'rgba(180,240,60,.5)' : 'rgba(160,220,200,.25)' });
export const steam = (x, y, green) => add({ k: green ? PUFF : SMOKE, x, y, vx: R(-14, 14), vy: -R(60, 110), r: 26, gr: 34, life: 2.4, a: green ? .5 : .28, rot: R(0, 6), vr: .4 });
/** Three (or n) lamps that show how far a repeated action has got. */
export function pips(x, y, n, of) { cx.save(); const g = 62; for (let i = 0; i < of; i++) { const a = x + (i - (of - 1) / 2) * g; cx.beginPath(); cx.arc(a, y, 22, 0, 7); cx.fillStyle = '#2f1d4d'; cx.fill(); cx.beginPath(); cx.arc(a, y, 15, 0, 7); cx.fillStyle = i < n ? '#b6ea4c' : 'rgba(255,243,218,.25)'; cx.fill(); if (i < n) { cx.globalCompositeOperation = 'lighter'; cx.globalAlpha = .5; cx.drawImage(PALE, a - 40, y - 40, 80, 80); cx.globalAlpha = 1; cx.globalCompositeOperation = 'source-over'; } } cx.restore(); }

// ---------- moving around
const over = v => /^o\d$/.test(v);
export function chrome() { document.body.dataset.v = view === 'title' ? 'title' : view === 'out' ? 'out' : over(view) ? 'room' : 'close'; fit(); spots(); bar(); }
export function go(to, quick) {
  return new Promise(ok => {
    if (trans || spin) return ok(); hush(); const from = view; room.leave && room.leave(from, to);
    let zc = [PW / 2, PH / 2]; const zone = over(to) ? from : to, z = Object.keys(M('o' + az).rect || {}).find(k => k === zone || (room.zones().find(q => q[0] === k) || [])[2] === zone);
    if (z && (over(to) || over(from))) zc = mid(M('o' + az).rect[z]);
    if (!over(to) && over(from)) sfx.whoosh(); clearP(); trans = { from, to, t: 0, d: reduced ? .01 : quick ? .25 : .38, zc, out: over(to), ok }; view = to; if (room.views[to] && room.views[to].enter) room.views[to].enter(); chrome(); setMusic(!(room.views[to] && room.views[to].quiet));
  });
}
export const back = () => { if (busy || trans) return; const v = room && room.views[view]; if (!v) return; if (v.up && X.via) { X.via = 0; return go(v.up); } sfx.tap(); sel = null; go('o' + az); };
export function turn(d) { if (busy || trans || spin || !over(view)) return; sfx.whoosh(); spin = { p: az * 8, to: az * 8 + d * 8 }; }
/** Jump straight to the ending picture. */
export function toEnd() { X.end = { t: T, hop: 0 }; clearP(); sel = null; S.inv = []; view = 'out'; chrome(); }

// ---------- hot spots: big, forgiving, and real buttons for keyboards and VoiceOver
export let HS = [];
export function spots() {
  if (view === 'title' || !room) HS = []; else if (view === 'out') HS = room.end.spots();
  else if (over(view)) { const t = tapMap(view); HS = room.zones().filter(z => t.at[z[0]]).map(([k, label, v]) => ({ id: k, label, b: t.at[k].b, at: t.at[k].c, act: () => typeof v === 'function' ? v() : go(v || k) })); }
  else HS = room.views[view].spots();
  const L = $('hot'); L.textContent = '';
  for (const h of HS) { const b = h.b || [h.c[0] - h.r, h.c[1] - h.r, h.c[0] + h.r, h.c[1] + h.r]; h.box = b; const e = document.createElement('button'), [x, y] = toCss(b[0], b[1]); e.style.cssText = `left:${x}px;top:${y}px;width:${(b[2] - b[0]) * cam.s}px;height:${(b[3] - b[1]) * cam.s}px`; e.setAttribute('aria-label', h.label); e.dataset.id = h.id; e.onclick = ev => { if (ev.detail === 0) { unlock(); fire(h); } }; L.append(e); }
}
function fire(h) { if (busy || trans || spin) return; hush(); h.act(sel); }
// In the room view, what you tap is what you see: art/bake.py shot a ray through every spot to find out what is there.
let maps = {};
function tapMap(v) {
  const k0 = room.tapKey ? room.tapKey() : 'tap', id = v + k0; if (maps[id]) return maps[id];
  const { step, names, runs } = M(v)[k0], w = Math.floor(PW / step), h = Math.floor(PH / step), g = new Uint8Array(w * h), at = {}; let n = 0;
  for (let i = 0; i < runs.length; i += 2) { g.fill(runs[i], n, n + runs[i + 1]); n += runs[i + 1]; }
  names.forEach((z, k) => { const c = []; for (let i = 0; i < g.length; i++) if (g[i] === k + 1) c.push([(i % w + .5) * step, (Math.floor(i / w) + .5) * step]); if (c.length < 5) return; const mx = c.reduce((a, p) => a + p[0], 0) / c.length, my = c.reduce((a, p) => a + p[1], 0) / c.length, xs = c.map(p => p[0]), ys = c.map(p => p[1]); at[z] = { b: [Math.min(...xs) - step, Math.min(...ys) - step, Math.max(...xs) + step, Math.max(...ys) + step], c: c.reduce((a, p) => Math.hypot(p[0] - mx, p[1] - my) < Math.hypot(a[0] - mx, a[1] - my) ? p : a) }; });
  return maps[id] = { step, w, h, g, names, at };
}
function pickRoom(x, y) {
  const t = tapMap(view), r = Math.ceil(24 / cam.s / t.step), cx0 = Math.floor(x / t.step), cy0 = Math.floor(y / t.step); let best = null, bd = 1e9;
  for (let j = -r; j <= r; j++) for (let i = -r; i <= r; i++) { const a = cx0 + i, b = cy0 + j; if (a < 0 || b < 0 || a >= t.w || b >= t.h) continue; const k = t.g[b * t.w + a]; if (!k) continue; const d = Math.hypot(i, j); if (d < bd && d <= r) { const h = HS.find(q => q.id === t.names[k - 1]); if (h) { bd = d; best = h; } } }
  return best;
}
function pick(x, y) {
  if (over(view)) return pickRoom(x, y);
  let best = null, bs = 1e9; const near = 26 / cam.s;
  for (const h of HS) { const b = h.box, dx = Math.max(b[0] - x, 0, x - b[2]), dy = Math.max(b[1] - y, 0, y - b[3]), d = Math.hypot(dx, dy); if (d > near) continue; const c = mid(b), area = Math.sqrt((b[2] - b[0]) * (b[3] - b[1])); const s = d * 8 + area + (h.c && d === 0 ? -60 : 0) + Math.hypot(x - c[0], y - c[1]) * .35; if (s < bs) { bs = s; best = h; } }
  return best;
}

// ---------- touch and mouse. A view can catch a drag: down(p) returns { move(p, moved), up(p, moved) } and up returns true if it used it.
const stageEl = $('stage'); let G = null, drag = null;
export let tapped = [0, 0];   // where the last tap landed, in picture units
export const near = (L, p, r) => { let b = -1, bd = r; L.forEach((q, i) => { const d = Math.hypot(q[0] - p[0], q[1] - p[1]); if (d < bd) { bd = d; b = i; } }); return b; };
stageEl.addEventListener('pointerdown', e => {
  if (G || (e.button && e.pointerType === 'mouse')) return; unlock(); const p = toPic(e.clientX, e.clientY); G = { id: e.pointerId, x: e.clientX, y: e.clientY, t: performance.now(), p, mv: 0 }; try { stageEl.setPointerCapture(e.pointerId); } catch { }
  if (trans || !room) return; const v = room.views[view]; drag = v && v.down && !sel && (!busy || v.live) ? v.down(p) : null;
});
stageEl.addEventListener('pointermove', e => {
  if (!G || e.pointerId !== G.id) return; const dx = e.clientX - G.x, dy = e.clientY - G.y; G.mv = Math.max(G.mv, Math.hypot(dx, dy));
  if (drag) return drag.move && drag.move(toPic(e.clientX, e.clientY), G.mv);
  if (over(view) && !busy && !trans && (!spin || spin.live) && G.mv > 9) spin = { live: 1, p: az * 8 - dx / Math.min(cam.w, 620) * 13 };
});
function up(e) {
  if (!G || e.pointerId !== G.id) return; const g = G; G = null; const p = toPic(e.clientX, e.clientY);
  if (drag) { const d = drag; drag = null; if (d.up && d.up(p, g.mv)) return; }
  if (spin && spin.live) { const v = (e.clientX - g.x) / Math.max(1, performance.now() - g.t), q = az * 8; let to = Math.round(spin.p / 8) * 8; if (to === q && Math.abs(v) > .25 && Math.abs(spin.p - q) > .6) to = q + (v < 0 ? 8 : -8); spin = { p: spin.p, to }; return; }
  if (e.type === 'pointercancel' || g.mv > 14 || busy || trans || spin) return;
  tapped = p; const h = pick(...p); if (h) return fire(h); const close = room && room.views[view];
  if (close && (p[1] < 0 || p[1] > PH || p[0] < 0 || p[0] > PW)) return back(); if (sel) { sel = null; bar(); } else if (close) hush();
}
stageEl.addEventListener('pointerup', up); stageEl.addEventListener('pointercancel', up);
addEventListener('keydown', e => { const boxed = $('veil').classList.contains('on'); if (e.key === 'Escape') { if (boxed) closeBox(); else back(); } if (over(view) && !boxed) { if (e.key === 'ArrowLeft') turn(-1); if (e.key === 'ArrowRight') turn(1); } });
for (const ev of ['gesturestart', 'dblclick', 'contextmenu', 'selectstart']) document.addEventListener(ev, e => e.preventDefault(), { passive: false });
document.addEventListener('touchmove', e => { if (!e.target.closest('#bar, #boxin, #rooms')) e.preventDefault(); }, { passive: false });

// ---------- drawing
function drawRoom(i, dt) {
  const v = 'o' + i, f = F(), m = M(v); pic(v);
  for (const [n, on] of room.swaps(f, m)) if (on && m.swap && m.swap[n]) pic(`${v}__${n}`, ...xywh(v, n));
  room.over(i, m, f, dt);
  if (X.show > T || (!S.seen.tap && T - X.t0 > 2.5)) { const a = .5 + .5 * Math.sin(T * 6); for (const h of HS) { if (!h.at) continue; cx.save(); cx.globalAlpha *= .35 + .55 * a; cx.fillStyle = '#fff3a8'; cx.strokeStyle = '#3a2350'; cx.lineWidth = 5; starPath(cx, h.at[0], h.at[1], 20 + 6 * a, T); cx.stroke(); cx.fill(); cx.restore(); } }
}
const SK = Array.from({ length: 90 }, () => [Math.random(), Math.random() ** 1.4, R(.5, 1.7), R(0, 6)]), BATS = Array.from({ length: 5 }, (_, i) => [i * .23, .1 + i * .045, R(.03, .05), R(0, 6)]), NIGHT = ['#1a1140', '#43246f', '#241238'];
let skyC;
function backdrop() {
  const w = cam.w, h = cam.h, k = cam.dpr, col = (view !== 'title' && room && room.sky) || NIGHT; cx.setTransform(k, 0, 0, k, 0, 0); if (!skyC || skyC.w !== w || skyC.h !== h || skyC.col !== col) { skyC = cx.createLinearGradient(0, 0, 0, h); skyC.w = w; skyC.h = h; skyC.col = col; col.forEach((c, i) => skyC.addColorStop(i / (col.length - 1), c)); } cx.fillStyle = skyC; cx.fillRect(0, 0, w, h);
  for (const [a, b, r, p] of SK) { cx.globalAlpha = .4 + .4 * Math.sin(T * 1.3 + p); cx.fillStyle = '#fff4d6'; cx.beginPath(); cx.arc(a * w, b * h * .75, r, 0, 7); cx.fill(); }
  cx.globalAlpha = 1; const mr = Math.min(w * .17, h * .11), mx = Math.min(w * .8, w / 2 + h * .42), my = view === 'title' || w > h ? h * .27 : Math.max(h * .16, 120); cx.drawImage(PALE, mx - mr * 2.6, my - mr * 2.6, mr * 5.2, mr * 5.2); cx.fillStyle = '#f7efc9'; cx.beginPath(); cx.arc(mx, my, mr, 0, 7); cx.fill(); cx.fillStyle = 'rgba(214,200,150,.5)'; for (const [a, b, r] of [[-.35, -.2, .2], [.3, .25, .26], [.1, -.45, .12], [-.2, .45, .14]]) { cx.beginPath(); cx.arc(mx + a * mr, my + b * mr, r * mr, 0, 7); cx.fill(); }
  cx.fillStyle = '#1b0f36'; for (const [o, y, s, p] of BATS) { const x = ((o + T * s * .5) % 1.2 - .1) * w, yy = y * h + Math.sin(T * 1.6 + p) * 14 + h * .03, f = Math.sin(T * 11 + p) * 5, z = Math.min(w, 700) * .014; cx.beginPath(); cx.moveTo(x, yy + z * .5); cx.quadraticCurveTo(x - z, yy - z * .3, x - z * 2.4, yy - f); cx.quadraticCurveTo(x - z * 1.2, yy - z * 1.2 - f * .3, x, yy - z * .5); cx.quadraticCurveTo(x + z * 1.2, yy - z * 1.2 - f * .3, x + z * 2.4, yy - f); cx.quadraticCurveTo(x + z, yy - z * .3, x, yy + z * .5); cx.fill(); }
}
export const title = { draw() { } };
function drawView(v, dt) {
  if (v === 'title') return title.draw(dt); if (v === 'out') return room.end.draw(dt); if (over(v)) return drawRoom(+v[1], dt);
  cx.save(); cx.beginPath(); cx.roundRect ? cx.roundRect(0, 0, PW, PH, 46) : cx.rect(0, 0, PW, PH); cx.clip(); room.views[v].draw(dt); cx.restore();
}
let last = 0;
function frame(now) {
  requestAnimationFrame(frame); const dt = Math.min(.05, (now - last) / 1000 || .016); last = now; T += dt; if (document.hidden) return;
  if (view !== 'title' && !F().won) { S.secs += dt; if (T - X.prog > 100 && !busy && !X.nudged) { X.nudged = 1; document.body.classList.add('nudge'); if (!S.hints) say('Stuck? Tap the green light bulb for a hint.', 6000); } if (X.nudged && T - X.prog < 1) X.nudged = 0; }
  cam.shake = Math.max(0, cam.shake * .9 - .2); if (X.tick) X.tick(dt); stepP(dt); backdrop();
  if (trans) { trans.t = Math.min(1, trans.t + dt / trans.d); const u = trans.t, e = u * u * (3 - 2 * u), [zx, zy] = trans.zc; const a = trans.out ? trans.to : trans.from, b = trans.out ? trans.from : trans.to, q = trans.out ? 1 - e : e; setT(1 + q * 1.5, zx, zy); cx.globalAlpha = Math.max(0, 1 - q * 1.35); drawView(a, dt); setT(.72 + .28 * q, zx, zy); cx.globalAlpha = Math.max(0, Math.min(1, q * 1.6 - .5)); drawView(b, dt); cx.globalAlpha = 1; if (u >= 1) { const ok = trans.ok; trans = null; clearP(); spots(); ok(); } }
  else if (spin) {
    if (!spin.live) { const d = spin.to - spin.p, st = Math.sign(d) * Math.min(Math.abs(d), Math.max(.12, Math.abs(d) * .16) * dt * 60 * .9); spin.p += st; if (Math.abs(spin.to - spin.p) < .05) { az = ((spin.to / 8) % 4 + 4) % 4; view = 'o' + az; spin = null; clearP(); S.seen.turn = 1; spots(); $('swipe').classList.remove('on'); } }
    setT(); if (spin) { const i = ((Math.round(spin.p) % 32) + 32) % 32; i % 8 ? pic(`spin${i >> 3}${i % 8}`) : drawRoom(i / 8, dt); } else drawView(view, dt);
  } else { setT(); drawView(view, dt); }
  if (!spin) { setT(); drawP(); }
  if (X.flash > 0) { cx.setTransform(1, 0, 0, 1, 0, 0); cx.fillStyle = `rgba(240,255,200,${X.flash})`; cx.fillRect(0, 0, cv.width, cv.height); X.flash -= dt * .9; }
}
export function fit() {
  const st = $('safe').getBoundingClientRect(), close = !!(room && room.views[view]), title = view === 'title', tall = innerHeight > innerWidth * 1.2;
  if (view === 'out') { const c = $('win'), on = c.classList.contains('on') && tall; resize(st.top + 8, on ? c.offsetHeight + 34 : 20, 1.12, tall ? 1080 : 1240); if (!tall && c.classList.contains('on')) cam.ox -= Math.min(cam.ox, c.offsetWidth * .55); return; }
  resize(title ? st.top + innerHeight * (tall ? .2 : .1) : st.top + (tall ? 58 : 10), innerHeight - st.bottom + (title ? innerHeight * (tall ? .2 : .06) : 84), close ? 1.05 : title ? 1.12 : 1.13, close || title ? PH : 1120);
}
addEventListener('resize', () => { fit(); spots(); }); addEventListener('orientationchange', () => setTimeout(() => { fit(); spots(); }, 250));
document.addEventListener('visibilitychange', () => { suspend(document.hidden); if (document.hidden && view !== 'title') save(); }); addEventListener('pagehide', () => { if (view !== 'title') save(); });
export const begin = () => requestAnimationFrame(frame);

// ---------- opening a room
let loading = 0;
export async function openRoom(r, onStep) {
  const me = ++loading, items = Object.keys(r.items).filter(i => !(r.paper || []).includes(i)), names = [...(r.extra || [])];
  for (const v in r.meta) if (v !== 'out' || r.base !== 'art/') { names.push(v); for (const n of ['glow', 'glow2']) if (r.meta[v][n]) names.push(`${v}__${n}`); for (const k of ['cut', 'swap']) for (const n in r.meta[v][k] || {}) names.push(`${v}__${n}`); }
  for (let q = 0; q < 4; q++) for (let j = 1; j < 8; j++) names.push(`spin${q}${j}`); for (const i of items) names.push('item_' + i);
  const gang = (r.cast || []).filter(n => !img['cast_' + n]), all = names.length + gang.length; let a = 0, b = 0; const tell = () => onStep && onStep((a * gang.length + b * names.length) / all);
  const [folk, got] = await Promise.all([loadAll(gang, p => { a = p; tell(); }, 'art/cast/'), loadAll([...new Set(names)], p => { b = p; tell(); }, r.base)]); for (const n in folk) img['cast_' + n] = folk[n]; if (me !== loading) return false;
  if (room) for (const n of room.loaded || []) delete img[n];
  Object.assign(img, got); r.loaded = Object.keys(got); room = r; maps = {}; setMeta(r.meta); for (const k in pics) if (k !== 'gusicon') delete pics[k]; for (const i of items) pics[i] = img['item_' + i].src; r.pictures && r.pictures(); pics.hint = pics.hint || pics.gusicon;
  await Promise.allSettled(['o0', 'o1', 'o2', 'o3'].map(n => img[n].decode())); return me === loading;
}
export function start(again) {
  const s = again ? null : peekSave(room); if (s && s.seen.intro && !s.f.won) { setS(s); hintAt = -1; } else reset();
  $('win').classList.remove('on'); document.body.classList.remove('nudge'); sel = null; az = 0; calm(); closeBox(); save(true);
  return go('o0').then(() => { if (!S.seen.intro) { S.seen.intro = 1; save(); box(`<img class="big small" src="${pics.intro || pics.gusicon}" alt="">${room.intro}<button id="ok">${room.okText || 'Let me out'}</button>`, '', () => { X.t0 = X.prog = T; $('swipe').classList.add('on'); }); $('ok').onclick = () => { sfx.tap(); closeBox(); }; } else say(room.welcome || 'Welcome back. It still smells.'); });
}
/** Set by game.js: what the “More rooms” button does. */
export const hooks = { leave() { } };
export function winCard() {
  const b = best()[room.id], old = b && b.secs, r = record(room.id, S.secs, S.hints), top = !old || S.secs < old; const [h, p, tip] = room.won;
  $('win').innerHTML = `<h1>${h}</h1><p>${p}</p><dl><div><dt>Time</dt><dd>${clock(S.secs)}</dd></div><div><dt>${S.burps > 3 ? 'Toots and burps' : 'Toots tooted'}</dt><dd>${S.toots + (S.burps || 0)}</dd></div><div><dt>Hints</dt><dd>${S.hints}</dd></div></dl>${old ? `<p class="best">${top ? 'A new best on this phone!' : `Best on this phone: ${clock(r.secs)}`}</p>` : ''}<p class="tip">${tip}</p><div class="two"><button id="again" class="ghost">Play again</button><button id="pickroom">More rooms</button></div>`;
  $('win').classList.add('on'); fit(); spots(); $('again').onclick = () => { sfx.tap(); start(true); }; $('pickroom').onclick = () => { sfx.tap(); hooks.leave(); };
}
export const quitTo = () => { save(true); $('win').classList.remove('on'); document.body.classList.remove('nudge'); closeBox(); hush(); sel = null; view = 'title'; trans = spin = null; clearP(); chrome(); };
