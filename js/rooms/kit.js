// Things the newer rooms share: the gang, number wheels, simple hot spots and the party at the end.
import { cx, img, cam, add, gas, sparkle, PUFF, PUFF2, PALE, LIME } from '../stage.js';
import { S, X, F, T, R, say, wrong, toot, burp, word, pt, spots, wait, busy } from '../engine.js';
import { sfx, fart, belch } from '../audio.js';

/** A hot spot. area is [x0, y0, x1, y1] or [x, y, radius]. tap: words to say or a function. uses: what each carried thing does here. */
export const hot = (id, label, area, tap, uses = {}) => ({ id, label, ...(area.length === 4 ? { b: area } : { c: [area[0], area[1]], r: area[2] }), act: i => { if (i) return uses[i] ? uses[i](i) : uses['*'] ? uses['*'](i) : wrong(i); return typeof tap === 'function' ? tap() : say(Array.isArray(tap) ? turnOf(id, tap) : tap); } });
/** Lines that take turns. */
export const turnOf = (k, L) => { const n = X.line[k] || 0; X.line[k] = n + 1; return L[n % L.length]; };
export const done = () => { F().won = 1; };
export const until = async (sec, fn) => { const t0 = T; while (T - t0 < sec) { fn && fn((T - t0) / sec); await wait(30); } };

// ---------- the gang: pictures from art/cast, measured in metres
const SIZE = { gus: [2, .95], quib: [1.25, .52], otter: [1.05, .47], mildew: [2.9, 1.22] };
export const GANG = ['gus', 'gus_strain', 'gus_happy', 'gus_side', 'gus_side_strain', 'quib', 'quib_puff', 'quib_burp', 'mildew', 'otter0', 'otter1', 'otter2', 'otter3', 'otter4', 'otter3_head'];
/** Draw one of them standing at (x, y). m: how many picture units one metre is. */
export function cast(n, x, y, m, { flip = 0, rot = 0, sx = 1, sy = 1, a = 1, shadow = .34, below } = {}) {
  const i = img['cast_' + n]; if (!i) return; const [w, h] = SIZE[n.match(/^[a-z]+/)[0]], s = w * m, f = .5 + h / w;
  if (shadow && below == null) { cx.save(); cx.globalAlpha *= shadow * a; cx.fillStyle = '#1c0f33'; cx.beginPath(); cx.ellipse(x, y, s * .17, s * .045, 0, 0, 7); cx.fill(); cx.restore(); }
  cx.save(); cx.globalAlpha *= a; if (below != null) { cx.beginPath(); cx.rect(-500, -500, 2200, below + 500); cx.clip(); } cx.translate(x, y); cx.rotate(rot); cx.scale(flip ? -sx : sx, sy); cx.drawImage(i, -s / 2, -s * f, s, s); cx.restore();
}
/** Draw something you can carry, lying in the scene. */
export function lying(i, x, y, s, { bob = 4, rot = 0, a = 1, shadow = 0 } = {}) { const p = img['item_' + i]; if (!p) return; cx.save(); cx.globalAlpha *= a; if (shadow) { cx.save(); cx.globalAlpha *= .3; cx.fillStyle = '#1c0f33'; cx.beginPath(); cx.ellipse(x, y + s * .36, s * .3, s * .07, 0, 0, 7); cx.fill(); cx.restore(); } cx.translate(x, y + Math.sin(T * 2.6 + x) * bob); cx.rotate(rot); cx.drawImage(p, -s / 2, -s / 2, s, s); cx.restore(); }
/** Bits flying off an otter. */
export function bits(x, y, n = 3) { for (let k = 0; k < n; k++) { const i = img['item_' + ['ear', 'paw', 'tail'][k % 3]] || img.cast_bit; if (i) add({ k: i, x, y, vx: R(-420, 420), vy: R(-760, -420), ay: 1500, r: 60, vr: R(-9, 9), life: 1.15, a: 1 }); } sfx.pop(); }

// ---------- number wheels
export function wheel(x, y, w, h, v, u = 0, { of = 10, draw, col = '#3a2350', paper = '#fbf7ee' } = {}) {
  cx.save(); cx.beginPath(); cx.rect(x - w / 2, y - h / 2, w, h); cx.clip(); if (paper) { cx.fillStyle = paper; cx.fillRect(x - w / 2, y - h / 2, w, h); } cx.fillStyle = col; cx.font = `800 ${h * .86}px ui-rounded, "SF Pro Rounded", system-ui, sans-serif`; cx.textAlign = 'center'; cx.textBaseline = 'middle';
  const one = (q, yy) => draw ? draw(q, x, yy, Math.min(w, h)) : cx.fillText(q, x, yy + 4); one(v, y + u * h); if (u) one((v + of - 1) % of, y + (u - 1) * h);
  const g = cx.createLinearGradient(0, y - h / 2, 0, y + h / 2); g.addColorStop(0, 'rgba(58,35,80,.55)'); g.addColorStop(.3, 'rgba(58,35,80,0)'); g.addColorStop(.7, 'rgba(58,35,80,0)'); g.addColorStop(1, 'rgba(58,35,80,.55)'); cx.fillStyle = g; cx.fillRect(x - w / 2, y - h / 2, w, h); cx.restore();
}
export const text = (s, x, y, size, col = '#2f1d4d', { rot = 0, w = 800, align = 'center', font = 'ui-rounded, "SF Pro Rounded", system-ui, sans-serif', max } = {}) => { cx.save(); cx.translate(x, y); cx.rotate(rot); cx.font = `${w} ${size}px ${font}`; cx.textAlign = align; cx.textBaseline = 'middle'; cx.fillStyle = col; cx.fillText(s, 0, 0, max); cx.restore(); };
export const HAND = '"Chalkboard SE", "Comic Sans MS", ui-rounded, sans-serif';
export const shine = (x, y, r, a = 1, k = PALE) => { cx.save(); cx.globalCompositeOperation = 'lighter'; cx.globalAlpha *= a; cx.drawImage(k, x - r, y - r, r * 2, r * 2); cx.restore(); };
export function panel(x, y, w, h, r, col, edge = '#2f1d4d', lw = 10) { cx.beginPath(); cx.roundRect ? cx.roundRect(x, y, w, h, r) : cx.rect(x, y, w, h); cx.fillStyle = col; cx.fill(); if (lw) { cx.lineWidth = lw; cx.strokeStyle = edge; cx.stroke(); } }

// ---------- the end of a room: everyone turns up, and Gus still has plenty left
const GUS = ['More? There’s always more.', 'Encore!', 'The neighbours have moved out.', 'Gus is just warming up.', 'That one had a tune in it.', 'Somewhere, a dog is howling.', 'The moon just put on a peg.', 'New record! Probably.'], QUIB = ['“Pardon me.”', '“BETTER out than in, old bean.”', '“That was the soup.”', '“And THAT was last Tuesday.”'], BITS = ['“My bits! …Found them.”', '“Has anyone seen my ear? I can’t hear you.”', 'Click, clack, pop. Good as new.', '“That’s MY tail!” “No, that’s MY tail!”'];
/** at: where each one stands in the room's “out” picture: [x, y, metre], and 1 if they are up in the air. extra: more drawing, behind or in front. */
export function party({ at, behind, front, more = [] }) {
  const E = () => X.end || (X.end = { t: T }), big = () => { const e = E(), [x, y, m] = at.gus; e.gus = 1.1; e.n = (e.n || 0) + 1; cam.shake = 30; toot(x - m * .3, y - m * .7, { n: 34, dx: -.7, dy: -.25, power: 620, size: 78, spread: .55, life: 2.1 }, 'big'); word(['PRRRT!', 'BRAAAP!', 'FWOOOMP!', 'PFFFFT!'][Math.random() * 4 | 0], x, y - m * 2, 110); if (e.n % 10 === 0) { fart('grand'); X.flash = .8; say(`${e.n} mega farts! The hut is applying for a new roof.`); sparkle(x, y - m, 30, 420); } else if (e.n % 3 === 1) say(turnOf('gus', GUS), 1800); };
  return {
    spots() {
      if (busy && !F().won) return []; const L = [], [gx, gy, gm] = at.gus, [qx, qy, qm] = at.quib; L.push({ id: 'gus', label: 'Gus', b: [gx - gm * .45, gy - gm * 1.95, gx + gm * .45, gy], act: big });
      L.push({ id: 'quib', label: 'Quibble', b: [qx - qm * .45, qy - qm * 1.1, qx + qm * .45, qy], act: () => { E().quib = 1.3; belch('mega'); S.burps++; for (let i = 0; i < 9; i++) add({ k: 'ring', x: qx - qm * .1, y: qy - qm * .62, vx: -420, vy: -160, r: 14, gr: 260, life: 1.2, t: -i * .11, c: '#ffe9a8' }); word('BUUUURRRP!', qx, qy - qm * 1.4, 104, '#ffe08a'); cam.shake = 26; say(turnOf('quib', QUIB), 1800); } });
      at.otters.forEach(([x, y, m], i) => L.push({ id: 'otter' + i, label: 'Otterbit', b: [x - m * .3, y - m, x + m * .3, y], act: () => { const e = E(); e['o' + i] = .9; bits(x, y - m * .5, 3); say(turnOf('bits', BITS), 1800); } }));
      if (at.mildew) { const [x, y, m] = at.mildew; L.push({ id: 'mildew', label: 'Madam Mildew', b: [x - m * .5, y - m * 2.3, x + m * .5, y], act: () => { sfx.giggle(); toot(x + m * .3, y - m * .6, { n: 12, dx: 1, dy: -.2, power: 260 }, 'witch'); say(turnOf('mil', ['“That’s MY apprentice!”', '“I taught them everything they smell.”', '“Ooh, was that me?”']), 1800); } }); }
      return L.concat(more);
    },
    draw(dt) {
      const e = E(), t = T - e.t; for (const k in e) if (k !== 't' && k !== 'n' && e[k] > 0) e[k] = Math.max(0, e[k] - dt); behind && behind(t);
      const hop = i => Math.abs(Math.sin(T * 5 + i * 1.7)) * 16, L = []; if (at.mildew) L.push([at.mildew, m => cast('mildew', m[0], m[1] - hop(3) * .6, m[2], { rot: Math.sin(T * 5) * .04, shadow: m[3] ? 0 : .34 })]);
      L.push([at.gus, m => { const g = e.gus > 0; cast(g ? 'gus_strain' : 'gus_happy', m[0] + (g ? Math.sin(T * 60) * 7 : 0), m[1] - (g ? 0 : hop(0) * .5), m[2], { sy: g ? .96 : 1, sx: g ? 1.04 : 1 }); }]); L.push([at.quib, m => cast(e.quib > .95 ? 'quib_puff' : e.quib > 0 ? 'quib_burp' : 'quib', m[0], m[1], m[2], { sy: 1 + Math.sin(T * 3) * .012, sx: e.quib > 0 && e.quib < .95 ? 1.05 : 1 })]);
      at.otters.forEach((m, i) => L.push([m, m => cast(e['o' + i] > 0 ? 'otter3_head' : 'otter' + i, m[0], m[1] - hop(i + 5), m[2], { rot: Math.sin(T * 6 + i) * .09 })]));
      L.sort((a, b) => a[0][1] - b[0][1]).forEach(([m, f]) => f(m)); front && front(t); if (Math.random() < (t < 4 ? .25 : .05)) { const [x, y, m] = at.gus; add({ k: Math.random() < .5 ? PUFF : PUFF2, x: x - m * .25, y: y - m * .6, vx: R(-160, -40), vy: R(-70, -20), r: 30, gr: 50, life: 2, a: .8, rot: R(0, 6) }); }
    },
  };
}
export { LIME, gas, sparkle, spots, pt, burp };
