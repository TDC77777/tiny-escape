// The stage: one canvas, pre-rendered pictures, sprites and gas. All positions are in picture units (1080 x 1500).
export let META = {};                       // where everything is in the pictures of the room that is open
export const setMeta = m => { META = { out: META.out, ...m }; };
export const PW = 1080, PH = 1500;
export const cv = document.getElementById('cv'), cx = cv.getContext('2d');
export const img = {};
export const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
export const cam = { s: 1, ox: 0, oy: 0, dpr: 1, w: 0, h: 0, shake: 0 };

/** Loads pictures and hands them back by name, so a room is only swapped in once all of it is here. */
export function loadAll(names, onStep, base = 'art/') {
  let done = 0; const got = {};
  const one = n => new Promise((ok, bad) => {
    const i = new Image(), src = base + n + '.webp'; let tries = 0;
    i.onload = () => { got[n] = i; onStep && onStep(++done / names.length); ok(); };
    i.onerror = () => { if (tries++ < 3) setTimeout(() => { i.src = `${src}?r=${tries}`; }, 400 * tries); else bad(new Error(src)); };
    i.src = self.ART?.[src] || src;   // ART: pictures carried inside a single-file copy
  });
  const q = names.slice(); const run = async () => { while (q.length) await one(q.shift()); };
  return Promise.all(Array.from({ length: 6 }, run)).then(() => got);
}

export function resize(top, bottom, wide, tall = PH) {   // tall: how much of the picture's height has to fit
  const w = innerWidth, h = innerHeight; cam.dpr = Math.min(devicePixelRatio || 1, w * h > 3e6 ? 1.5 : 2.5);
  if (cv.width !== Math.round(w * cam.dpr) || cv.height !== Math.round(h * cam.dpr)) { cv.width = Math.round(w * cam.dpr); cv.height = Math.round(h * cam.dpr); }
  cam.w = w; cam.h = h; const ah = h - top - bottom;
  cam.s = Math.min(ah / tall, w / PW * wide); cam.ox = (w - PW * cam.s) / 2; cam.oy = top + (ah - PH * cam.s) / 2;
}
export const toPic = (x, y) => [(x - cam.ox) / cam.s, (y - cam.oy) / cam.s];
export const toCss = (x, y) => [x * cam.s + cam.ox, y * cam.s + cam.oy];
export function setT(zoom = 1, zx = PW / 2, zy = PH / 2) {
  const k = cam.s * cam.dpr, sh = cam.shake && !reduced ? cam.shake : 0, jx = (Math.random() - .5) * sh, jy = (Math.random() - .5) * sh;
  cx.setTransform(k * zoom, 0, 0, k * zoom, (cam.ox + (zx + jx) * cam.s) * cam.dpr - zx * k * zoom, (cam.oy + (zy + jy) * cam.s) * cam.dpr - zy * k * zoom);
}
export function pic(n, x = 0, y = 0, w = PW, h = PH, a = 1) { const i = img[n]; if (!i || a <= 0) return; const g = cx.globalAlpha; cx.globalAlpha = g * a; cx.drawImage(i, x, y, w, h); cx.globalAlpha = g; }
export const rectOf = (v, n) => (META[v].cut && META[v].cut[n]) || (META[v].swap && META[v].swap[n]);
/** Draw a sprite of a view where it belongs, optionally moved, scaled (about its foot) or turned. */
export function spr(v, n, { dx = 0, dy = 0, sx = 1, sy = 1, rot = 0, a = 1, px = .5, py = 1 } = {}) {
  const b = rectOf(v, n), i = img[`${v}__${n}`]; if (!b || !i || a <= 0) return;
  const w = b[2] - b[0], h = b[3] - b[1], g = cx.globalAlpha; cx.save(); cx.globalAlpha = g * a;
  cx.translate(b[0] + w * px + dx, b[1] + h * py + dy); if (rot) cx.rotate(rot); cx.scale(sx, sy); cx.drawImage(i, -w * px, -h * py, w, h); cx.restore();
}
export function glow(n, a) { if (!img[n]) return; cx.save(); cx.globalCompositeOperation = 'lighter'; cx.globalAlpha *= a; cx.drawImage(img[n], 0, 0, PW, PH); cx.restore(); }

// ---------- soft sprites made once
function puffSprite(c1, c2, c3) {
  const c = document.createElement('canvas'); c.width = c.height = 160; const g = c.getContext('2d');
  const balls = [[80, 88, 46], [48, 84, 30], [114, 82, 32], [64, 56, 30], [98, 54, 28], [60, 112, 27], [102, 112, 28]];
  for (const [dx, dy, dr, col] of [[0, 0, 5, c3], [0, 0, 0, c1], [-5, -7, -10, c2]]) { g.fillStyle = col; for (const [x, y, r] of balls) { g.beginPath(); g.arc(x + dx, y + dy, Math.max(4, r + dr), 0, 7); g.fill(); } }
  return c;
}
export const PUFF = puffSprite('#a9dc3f', '#cdf26e', '#6f9e22'), PUFF2 = puffSprite('#8bcf3a', '#b4ea62', '#5b8c1e'), SMOKE = puffSprite('#b9b2d6', '#d8d3ee', '#9a92bd');
function dot(stops) { const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d'), r = g.createRadialGradient(64, 64, 0, 64, 64, 64); stops.forEach(([o, k]) => r.addColorStop(o, k)); g.fillStyle = r; g.fillRect(0, 0, 128, 128); return c; }
export const HOT = dot([[0, 'rgba(255,214,120,1)'], [.25, 'rgba(255,150,50,.75)'], [.6, 'rgba(255,80,20,.22)'], [1, 'rgba(255,60,0,0)']]);
export const WARM = dot([[0, 'rgba(255,205,120,.85)'], [.3, 'rgba(255,170,70,.3)'], [1, 'rgba(255,150,40,0)']]);
export const LIME = dot([[0, 'rgba(230,255,150,1)'], [.3, 'rgba(170,240,60,.5)'], [1, 'rgba(120,220,20,0)']]);
export const PALE = dot([[0, 'rgba(255,255,255,1)'], [.3, 'rgba(200,225,255,.5)'], [1, 'rgba(160,200,255,0)']]);

// ---------- particles
export let P = [];
export const clearP = () => { P = []; };
export const add = p => { if (P.length < 420) P.push({ t: 0, life: 1, vx: 0, vy: 0, ay: 0, drag: 0, r: 20, gr: 0, rot: 0, vr: 0, a: 1, ...p }); };
const R = (a, b) => a + Math.random() * (b - a);
/** A cloud of gas from (x, y) blowing towards (dx, dy). */
export function gas(x, y, { n = 9, dx = 0, dy = -.4, power = 160, size = 34, spread = .7, life = 1.5 } = {}) {
  for (let i = 0; i < n; i++) { const sp = power * R(.35, 1.1), a = Math.atan2(dy, dx) + R(-spread, spread); add({ k: Math.random() < .5 ? PUFF : PUFF2, x: x + R(-8, 8), y: y + R(-8, 8), vx: Math.cos(a) * sp, vy: Math.sin(a) * sp, ay: -26, drag: 1.7, r: size * R(.5, 1), gr: size * R(.6, 1.2), life: life * R(.7, 1.25), rot: R(0, 6), vr: R(-1, 1), a: .88 }); }
}
export function sparkle(x, y, n = 14, spread = 170) { for (let i = 0; i < n; i++) { const a = R(0, 6.3), s = R(.2, 1) * spread; add({ k: 'star', x, y, vx: Math.cos(a) * s, vy: Math.sin(a) * s - 60, ay: 190, drag: 1, r: R(7, 17), life: R(.5, 1.1), rot: R(0, 3), vr: R(-5, 5), c: ['#ffe27a', '#fff6cf', '#c9f26a', '#ffb0d0'][i % 4] }); } }
export function starPath(g, x, y, r, rot = 0, inner = .45) { g.beginPath(); for (let i = 0; i < 10; i++) { const a = rot - Math.PI / 2 + i * Math.PI / 5, q = i % 2 ? r * inner : r; g[i ? 'lineTo' : 'moveTo'](x + Math.cos(a) * q, y + Math.sin(a) * q); } g.closePath(); }
export function stepP(dt) {
  for (const p of P) { p.t += dt; const d = Math.exp(-p.drag * dt); p.vx *= d; p.vy = p.vy * d + p.ay * dt; p.x += p.vx * dt; p.y += p.vy * dt; p.r += p.gr * dt; p.rot += p.vr * dt; }
  P = P.filter(p => p.t < p.life);
}
export function drawP() {
  for (const p of P) {
    if (p.t < 0) continue; const u = p.t / p.life, a = p.a * Math.min(1, u * 9) * (1 - u) ** .8; if (a <= 0) continue; cx.save(); cx.globalAlpha *= a;
    if (p.add) cx.globalCompositeOperation = 'lighter';
    if (p.k === 'star') { cx.fillStyle = p.c; starPath(cx, p.x, p.y, p.r, p.rot); cx.fill(); }
    else if (p.k === 'txt') { cx.font = `800 ${p.r}px ui-rounded, "SF Pro Rounded", system-ui, sans-serif`; cx.textAlign = 'center'; cx.lineWidth = p.r * .16; cx.strokeStyle = '#2a1b45'; cx.lineJoin = 'round'; cx.fillStyle = p.c; cx.translate(p.x, p.y); cx.rotate(p.rot); cx.strokeText(p.s, 0, 0); cx.fillText(p.s, 0, 0); }
    else if (p.k === 'bub') { cx.strokeStyle = p.c; cx.lineWidth = 3; cx.beginPath(); cx.arc(p.x, p.y, p.r, 0, 7); cx.stroke(); cx.fillStyle = p.f; cx.fill(); cx.fillStyle = 'rgba(255,255,255,.8)'; cx.beginPath(); cx.arc(p.x - p.r * .3, p.y - p.r * .35, p.r * .2, 0, 7); cx.fill(); }
    else if (p.k === 'ring') { cx.strokeStyle = p.c; cx.lineWidth = 10 * (1 - u) + 3; cx.beginPath(); cx.arc(p.x, p.y, p.r, 0, 7); cx.stroke(); }
    else { cx.translate(p.x, p.y); cx.rotate(p.rot); cx.drawImage(p.k, -p.r, -p.r, p.r * 2, p.r * 2); }
    cx.restore();
  }
}
export function flames(x, y, w, h) {
  if (Math.random() < .75) add({ k: HOT, add: 1, x: x + R(-w, w), y: y + R(-4, 6), vx: R(-12, 12), vy: -h * R(1.1, 2), r: R(26, 48) * h / 130, gr: -26 * h / 130, life: R(.35, .75), a: .75 });
  if (Math.random() < .06) add({ k: HOT, add: 1, x: x + R(-w, w), y, vx: R(-40, 40), vy: -h * R(2, 3.4), r: 6, life: R(.6, 1.2) });
}
export function candleGlow(x, y, t, i, r = 70) { const f = .8 + .12 * Math.sin(t * 9 + i * 4) + .08 * Math.sin(t * 23 + i * 7); cx.save(); cx.globalCompositeOperation = 'lighter'; cx.globalAlpha *= .75 * f; cx.drawImage(WARM, x - r, y - r, r * 2, r * 2); cx.restore(); }
