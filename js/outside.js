// The hut from the outside: the title picture, and the first room's ending.
import { cx, img, pic, PUFF, add, gas } from './stage.js';
import { X, T, R, view } from './engine.js';
import { META } from './scenes.js';
const pt = (v, n) => META[v].pt[n], SW = META.out.swap.open;      // its pictures are kept as @out and so on, apart from the open room’s
export const gasOut = n => { const d = pt('out', 'door'); gas(d[0], d[1], { n, dx: .9, dy: .1, power: 620, size: 80, spread: .5, life: 2.6 }); };
export function drawOut() {
  const e = X.end || { hop: 0 }; e.hop = Math.max(0, (e.hop || 0) - .035); const h = Math.sin(e.hop * Math.PI) * 34, won = view === 'out', bob = Math.sin(T * 1.1) * 5; cx.save(); cx.translate(0, -h + bob); const sq = 1 + (h ? .02 : 0); pic('@out'); if (won) pic('@out__open', SW[0], SW[1], SW[2] - SW[0], SW[3] - SW[1]); cx.restore();
  if (Math.random() < .03) { const c = pt('out', 'chimney'); add({ k: PUFF, x: c[0] + R(-10, 10), y: c[1], vy: -80, vx: 26, r: 18, gr: 24, life: 2.8, a: .75, rot: R(0, 6) }); }
  if (won) {
    if (Math.random() < (T - e.t < 4 ? .12 : .035)) gasOut(1); const y = pt('out', 'yard'), t = T - e.t, u = Math.min(1, Math.max(0, (t - 1.3) / 2.2)), d = pt('out', 'door'), gx = d[0] + (y[0] - 60 - d[0]) * u, gy = d[1] + 60 + (y[1] + 30 - d[1] - 60) * u, i = img.gusB__g0, k = (.4 + .32 * u) * i.width * .62;
    if (u > 0) { cx.save(); cx.globalAlpha *= Math.min(1, u * 6); cx.translate(gx, gy); cx.rotate(Math.sin(t * 10) * .06 * (u < 1 ? 1 : 0)); const kh = k * i.height / i.width; cx.drawImage(i, -k / 2, -kh - (u < 1 ? Math.abs(Math.sin(t * 10)) * 12 : 0), k, kh); cx.restore(); }
    if (t > 1.6) { const a = (t - 1.6) * .85, x = 540 + Math.cos(a - 2.6) * 620, z = Math.sin(a - 2.6), yy = 300 + Math.sin(a * 2.1) * 46 + z * 60, s = .74 + z * .2, w = 520 * s, fl = Math.sin(a - 2.6) > 0 ? -1 : 1; cx.save(); cx.translate(x, yy); cx.scale(fl, 1); cx.rotate(Math.sin(a * 3) * .08); cx.drawImage(img['@fly'], -w / 2, -w * .69, w, w * 1500 / 1080); cx.restore(); if (Math.random() < .3) add({ k: PUFF, x: x - fl * w * .45, y: yy + 10, r: 14, gr: 30, life: 1.3, vx: -fl * 40, vy: 10, a: .7, rot: R(0, 6) }); }
  }
}
