// Room 2.
import { META } from './loo.scenes.js';
import { PW, cx, img, cam, pic, spr, LIME, add, gas, sparkle, candleGlow } from '../stage.js';
import { S, X, F, T, R, view, sel, busy, wait, save, say, hush, toot, word, burp, run, take, lose, nope, step, pips, pt, B, mid, grow, xywh, spots, go, steam, bubble, winCard, toEnd } from '../engine.js';
import { sfx, fart, belch, setMusic } from '../audio.js';
import { hot, turnOf, until, cast, lying, bits, wheel, text, shine, panel, party, GANG, HAND } from './kit.js';
import { CODE, WEIGHT, MIX, RECIPE, ITEMS, HINTS } from './loo.words.js';

const COL = [[214, 60, 50], [246, 200, 60], [44, 130, 190]], blend = L => L.length ? `rgb(${[0, 1, 2].map(k => Math.round(L.reduce((a, i) => a + COL[i][k], 0) / L.length)).join()})` : '#dff6f4';
// ---------- the pipes. Each square: its openings (0 up, 1 right, 2 down, 3 left) before turning.
const PIPE = [[0, 1], [0, 2], [0, 1], [0, 1], [0, 1, 2], [0, 1], [0, 1], [0, 1], [0, 1], [0, 2], [0, 1], [0, 2], [0, 2], [0, 1, 3], [0, 1], [0, 1]];
const START = [1, 0, 0, 3, 2, 1, 2, 3, 0, 0, 0, 1, 1, 1, 2, 0], opens = i => PIPE[i].map(d => (d + S.turns[i]) % 4);
/** Which squares the gas reaches from the bottom left, and whether it gets out at the top right. */
function flow() { const on = new Set(), q = [[12, 2]]; let out = false; while (q.length) { const [i, from] = q.pop(); if (!opens(i).includes(from) || on.has(i)) continue; on.add(i); for (const d of opens(i)) { const x = i % 4 + [0, 1, 0, -1][d], y = (i >> 2) + [-1, 0, 1, 0][d]; if (i === 3 && d === 0) out = true; else if (x >= 0 && x < 4 && y >= 0 && y < 4) q.push([y * 4 + x, (d + 2) % 4]); } } return { on, out }; }
function drawPipes(x, y, s) {
  const { on } = flow(), t = s / 4;
  for (let i = 0; i < 16; i++) {
    const a = X.spin && X.spin.i === i ? X.spin.u : 0, c = [x + (i % 4 + .5) * t, y + ((i >> 2) + .5) * t]; cx.save(); cx.translate(...c); cx.rotate(-a * Math.PI / 2); cx.lineCap = 'butt'; cx.lineJoin = 'round'; const o = opens(i), e = d => [[0, -t / 2], [t / 2, 0], [0, t / 2], [-t / 2, 0]][d];
    const path = () => { cx.beginPath(); if (o.length === 2) { cx.moveTo(...e(o[0])); cx.quadraticCurveTo(0, 0, ...e(o[1])); } else for (const d of o) { cx.moveTo(0, 0); cx.lineTo(...e(d)); } };
    for (const [w, col, dy] of [[.4, '#3b1d1a', 0], [.32, '#a8542a', 0], [.22, '#d98a4e', -.02], [.07, '#ffd9a8', -.06]]) { cx.save(); cx.translate(dy * t, dy * t); path(); cx.lineWidth = t * w; cx.strokeStyle = col; cx.stroke(); cx.restore(); }
    if (on.has(i)) { path(); cx.lineWidth = t * .17; cx.strokeStyle = '#c9ff5a'; cx.shadowColor = '#b6ff3c'; cx.shadowBlur = t * .16; cx.stroke(); cx.shadowBlur = 0; }
    for (const d of o) { const [ex, ey] = e(d); cx.save(); cx.translate(ex * .9, ey * .9); cx.rotate(d * Math.PI / 2); cx.fillStyle = '#3b1d1a'; cx.fillRect(-t * .23, -t * .055, t * .46, t * .11); cx.fillStyle = '#f0b84a'; cx.fillRect(-t * .21, -t * .035, t * .42, t * .07); cx.restore(); } cx.restore();
  }
}
const board = v => { const a = pt('pipes', 'a'), b = pt('pipes', 'b'); if (v === 'pipes') return [a[0], a[1], b[0] - a[0]]; const r = B('horn', 'board'), w = r[2] - r[0]; return [r[0] + w * .095, r[1] + w * .09, w * .81]; };

// ---------- puzzles
function pull() {
  if (busy) return; if (S.pulls >= 6) return say('That’s the whole roll. Boot, duck, plunger. How very odd.'); S.pulls++; X.roll = 1; sfx.cloth(); step(); save(); if (S.pulls % 2 === 0) sfx.dial();
  say(['Whirrr! There’s something printed on it.', 'Keep going…', 'It goes on and on…', 'Nearly at the end…', 'One more!', 'The last sheet! A boot, a duck and a plunger, in that order.'][S.pulls - 1], 2200); if (S.pulls === 6) { F().paper = 1; sfx.star(); save(); }
}
function plunge() {
  const f = F(); if (f.boot) return say('Clear as a mountain stream. A very green mountain stream.');
  return run(async () => { S.plunges++; X.plunge = 1; sfx.plop(); step(); const b = pt('toilet', 'bowl'); await wait(330); gas(b[0], b[1], { n: 5 + S.plunges * 4, power: 120 + S.plunges * 50 }); fart('small'); S.toots++; await wait(260);
    if (S.plunges < 4) return say(['Schlup! Something’s down there.', 'Schloop! It’s moving. Keep going!', 'SCHLORP! Nearly!'][S.plunges - 1]);
    sfx.rumble(); cam.shake = 14; say('Uh-oh…', 1200); await wait(900); toot(b[0], b[1], { n: 34, power: 560, size: 60, spread: .5 }, 'big'); X.fly = { t: T, from: b }; cam.shake = 26; await wait(1000); X.fly = null; f.boot = 1; take('boot', b[0], b[1] - 300, 'FWUMP! The toilet coughs up a soggy boot.'); });
}
const BIT = { paw: 0, ear: 1, tail: 2 };
function otter(i) {
  const f = F(); return it => {
    if (it in BIT) { if (BIT[it] !== i) return nope(`He tries on the ${it}. “Too small.” “That’s not mine!” “Is it a hat?”`); return run(async () => { lose(it); X.pop = { i, t: T }; const w = pt('tub', 'w')[i]; sfx.dial(); await wait(200); sfx.pop(); sparkle(w[0], w[1] - 190); f['fix' + i] = 1; say(['Click! “Oh, HELLO, paw!”', 'Pop! “I can HEAR again! …Who’s singing?”', 'Snap! “My tail! I’ve been going round in circles!”'][i]); await wait(1500); if (f.fix0 && f.fix1 && f.fix2) { say('“ALL BITS ON!” The Otterbits cheer, and throw you the duck!', 4000); for (let k = 0; k < 5; k++) { X['jump' + k] = 1; } fart('squeak'); X.duckFly = T; sfx.whoosh(); await wait(900); const d = pt('tub', 'duck'); f.duck = 1; X.duckFly = 0; take('duck', d[0], d[1] - 200, 'Squeak! You caught the rubber duck.'); } }); }
    if (it) return nope('The otters sniff it, pass it round, and hand it back.');
    const w = pt('tub', 'w')[i]; X['jump' + i] = 1; if (i > 2 || f['fix' + i]) { bits(w[0], w[1] - 200, 2); return say(turnOf('ott', ['Pop! Bits everywhere. He giggles and screws them back on.', '“We’re the Otterbits! We come apart!”', '“Don’t pull that. Or that. Ha ha! Or THAT!”'])); } say(['“I’m missing a paw! I can only do half a clap.”', '“You’ll have to speak up! I’m an ear short.”', '“My tail’s come off! I can only swim in circles.”'][i]);
  };
}
function squirt(i) {
  const f = F(); if (busy) return; X['sq' + i] = 1; sfx.glug(i); if (f.boost) return say('Best not. You’ve got one dangerous drink already.'); S.mix.push(i); step(); save(); X.pour = { i, t: T };
  if (S.mix.length < 4) return say([`A squirt of ${['ketchup', 'custard', 'swamp water'][i]}. ${4 - S.mix.length} more and it’s full.`][0], 1700);
  run(async () => { await wait(700); const g = pt('sink', 'glasstop'); if (S.mix.slice().sort().join() === RECIPE.slice().sort().join()) { sfx.win(); sparkle(...g, 26, 280); word('Bloop!', g[0], g[1] - 90, 70); await wait(500); f.boost = 1; S.mix = []; take('booster', ...g, 'It hums. It glows. It’s the famous Bottom Booster!'); } else { burp(g[0], g[1] - 20, { dx: 0, dy: -1, w: 'BLURRRP!' }); await wait(500); S.mix = []; say('The glass burps the whole lot out. Wrong mixture! Somebody must know the recipe…'); } });
}
function sing() { X.notes = T + 2.4; for (let k = 0; k < 6; k++) setTimeout(() => { if (view === 'shower') sfx.chime([0, 2, 4, 2, 5, 4][k]); }, k * 170); say(turnOf('song', ['♪ “Oh, TWO squirts of custard, all yellow and thick…” ♪', '♪ “…and ONE of swamp water to make it go quick…” ♪', '♪ “…with ONE ketchup kiss, and it’s ready to drink…” ♪', '♪ “…a BOTTOM BOOSTER! For making a stink!” ♪']), 4600); }
function weigh(i) { X.on = { i, t: T }; sfx.plop(); F().weighed = F().weighed || (i === 'boot' || i === 'duck' || i === 'plunger') && 1; save(); say(i === 'boot' ? 'The boot weighs 8. Mostly toilet water.' : `${ITEMS[i][0]}: ${WEIGHT[i]}.`); }
function dial(i) {
  if (busy) return; S.dial[i] = (S.dial[i] + 1) % 10; X['d' + i] = 1; sfx.dial(); save(); spots(); if (S.dial.join() !== CODE.join()) return;
  run(async () => { await wait(600); F().cab = 1; sfx.open(); const b = B('cabinet', 'door'); sparkle(...mid(b), 28, 320); toot(mid(b)[0], b[3], { n: 10 }); say('Ding! The cabinet swings open.'); });
}
function gulp() {
  run(async () => {
    lose('fizz'); const f = F(), m = pt('quibble', 'mouth'); say('Glug, glug, glug. “How very kind.”', 2200); sfx.gulp(); await wait(1500); X.q = 'puff'; sfx.rumble(); say('“Oh. Oh dear.”', 1500); await until(1.6, u => { cam.shake = 3 + u * 9; X.swell = u; });
    X.q = 'burp'; belch('mega'); S.burps++; word('BUUUUURRRRP!', 540, 330, 124, '#ffe08a'); await until(1.7, () => { cam.shake = 38; if (Math.random() < .8) add({ k: 'ring', x: m[0], y: m[1], vx: -300 + R(-90, 90), vy: R(-120, 120), r: 20, gr: 480, life: 1, c: '#ffe9a8' }); gas(m[0], m[1], { n: 2, dx: -1, dy: 0, power: 800, size: 70 }); });
    X.swell = 0; await go('pipes', true); cam.shake = 22; X.lid = T; f.cover = 1; sfx.crack(); say('CLANG! The burp blows the cover right off the pipes.', 2600); await wait(1900);
    await go('shower', true); X.curtain = 1; sfx.whoosh(); cam.shake = 14; await wait(350); word('EEEEK!', 540, 420, 130, '#ffd0ee'); sfx.giggle(); say('“DO YOU MIND?!”', 2200); await wait(2200); X.curtain = 0; sfx.cloth(); await wait(700);
    await go('tub', true); pt('tub', 'w').forEach(w => bits(w[0], w[1] - 190, 3)); await wait(300); pt('tub', 'w').forEach(w => bits(w[0], w[1] - 190, 2)); say('“MY BITS!” “MY BITS!” “MY BITS!” …Click. Click. Pop. All back on.', 3600); await wait(2400); X.q = 0; await go('quibble', true); say('“Pardon me,” says Quibble. “That’s better.”');
  });
}
function tug() {
  const f = F(), r = pt('hamper', 'rim'); if (!f.soaped) { X.tug = 1; sfx.cloth(); sfx.groan(); return say(turnOf('stuck', ['“Gus… stuuuck.” You pull and pull. He’s wedged in tight.', 'He’s stuck fast. If only he were slipperier.', '“Gus… only wanted… clean pants.”'])); }
  return run(async () => { S.tugs++; X.tug = 1; sfx.cloth(); fart('squeak'); S.toots++; step(); await wait(450); if (S.tugs < 3) return say(['Squeeeak! He’s sliding!', 'Squelch! One more!'][S.tugs - 1]); say('“Gus… coming… OUT!”', 1500); await wait(500); toot(r[0], r[1], { n: 40, power: 620, size: 66, spread: .8 }, 'big'); cam.shake = 30; X.out = T; word('POP!', r[0], r[1] - 420, 150); await wait(900); f.gus = 1; X.out = 0; take('valve', r[0], r[1] - 60, 'Gus shoots out like a cork and goes to stand by the golden horn. He was sitting on a valve wheel!'); });
}
function soapy() { return run(async () => { lose('soap'); F().soaped = 1; sfx.stir(); const r = pt('hamper', 'rim'); for (let k = 0; k < 24; k++) add({ k: 'bub', x: r[0] + R(-240, 240), y: r[1] + R(-240, 20), r: R(8, 26), gr: 14, vy: -R(30, 110), life: R(.8, 1.7), c: '#fff', f: 'rgba(255,200,230,.35)' }); await wait(500); say('Soapy from top to toe. Now pull!'); }); }
function turn(i) {
  if (busy) return; const f = F(); if (!f.valve) return nope('The pipes are stiff. There’s a red stub where a valve wheel should go.'); if (f.pipes) return say('Don’t touch a thing. It’s perfect.');
  S.turns[i] = (S.turns[i] + 1) % 4; X.spin = { i, u: 1 }; sfx.dial(); step(); save(); spots(); if (!flow().out) return;
  run(async () => { await wait(500); f.pipes = 1; sfx.win(); const [x, y, s] = board('pipes'); sparkle(x + s, y, 30, 360); say('Hisssss! The green glow runs all the way from the horn to the door.', 4200); });
}
// The needle swings; the green part is where to hit it.
const needle = () => Math.sin((T - (X.nt || 0)) * (1.9 + S.hits * .55)), GREEN = [.3, .86];
function gusTap() {
  const f = F(); if (busy) return; if (!f.drunk) { X.squeeze = .5; toot(...pt('horn', 'mouth'), { n: 6, dx: -1, power: 90, size: 24 }, 'small'); return say(f.pipes ? turnOf('g', ['A small one goes down the horn. The needle on the door hardly moves. Gus needs a boost.', '“Gus… empty.”']) : turnOf('g2', ['Prrp. It hisses out of the holes in the pipes.', '“Gus… likes… trumpet.”'])); }
  if (!f.pipes) { X.squeeze = .8; toot(...pt('horn', 'mouth'), { n: 18, dx: -1, power: 200, size: 40 }, 'big'); return say('What a waste! It all leaks out of the pipes. Join them up first.'); }
  const n = needle(), hit = n > GREEN[0] && n < GREEN[1]; X.squeeze = 1; if (!hit) { toot(...pt('horn', 'mouth'), { n: 5, dx: -1, power: 120, size: 22 }, 'squeak'); return say(n <= GREEN[0] ? 'Pfft. Too soon! Wait for the green.' : 'Pfft. Too late! Hit it in the green.', 1500); }
  S.hits++; step(); if (S.hits < 3) return run(async () => { X.stop = n; toot(...pt('horn', 'mouth'), { n: 16, dx: -1, power: 260, size: 44 }, 'big'); cam.shake = 10 + S.hits * 6; sfx.star(); word(['PERFECT!', 'AGAIN!'][S.hits - 1], 540, 700, 100); say(['BRAAAP! The needle jumps. Two more like that!', 'BRAAAAAP! The whole wall is shaking. One more!'][S.hits - 1], 1800); await wait(900); X.stop = null; X.nt = T; });
  finale(n);
}
function finale(n) {
  run(async () => {
    const f = F(); X.stop = n; hush(); setMusic(false); sfx.rumble(); say('“Gus… do… BIG ONE!”', 2400); await until(1.8, u => { cam.shake = 4 + u * 16; X.squeeze = 1; });
    fart('grand'); S.toots++; word('PRRRRRRT!', 560, 420, 150); await until(1.9, () => { cam.shake = 36; X.squeeze = 1; const m = pt('horn', 'mouth'); gas(m[0] + 60, m[1], { n: 3, dx: -1, dy: 0, power: 420, size: 60, spread: .4 }); });
    await go('pipes', true); const [x, y, s] = board('pipes'); await until(1.5, () => { cam.shake = 30; gas(x + R(0, s), y + R(0, s), { n: 1, power: 200, size: 40 }); }); await go('door', true); X.blow = T; const d = pt('door', 'dial'); say('“OCCUPIED! OCCUPIED! OCCUP…”', 2400);
    await until(2, u => { cam.shake = 20 + u * 26; gas(d[0], d[1], { n: 2, dx: R(-1, 1), dy: -.4, power: 380, size: 52 }); }); sfx.crack(); X.flash = 1; cam.shake = 60; f.won = 1; toEnd(); save(true); const e = pt('out', 'door'); gas(e[0], e[1], { n: 40, power: 700, size: 90, spread: 3, life: 2.4 }); await wait(1200); belch('small'); await wait(700); sfx.win(); setMusic(true); await wait(900); winCard();
  });
}

// ---------- places
const V = {
  toilet: {
    spots() { const f = F(), b = pt('toilet', 'bowl'), n = pt('toilet', 'nose'), c = pt('toilet', 'chain'), L = []; if (!f.gotPlunger) L.push(hot('plunger', 'Plunger', grow(B('toilet', 'plunger'), 20), () => { f.gotPlunger = 1; take('plunger', ...mid(B('toilet', 'plunger')), 'You take up the royal plunger.'); }));
      L.push(hot('bowl', 'Toilet bowl', [b[0] - 190, b[1] - 110, b[0] + 190, b[1] + 230], f.boot ? 'Clear as a mountain stream. A very green mountain stream.' : ['Blub. Blub. There’s something stuck down there.', 'You are not putting your hand in that.'], { plunger: plunge }), hot('face', 'The throne', [n[0] - 210, n[1] - 180, n[0] + 210, n[1] + 130], () => { sfx.talk(5); say(turnOf('throne', ['“Kneel before the throne. No, not like THAT.”', '“I am King Flush the Second. The First was blocked.”', '“One does get dreadfully backed up.”'])); }), hot('chain', 'Flush handle', [c[0], c[1] + 60, 90], () => { sfx.whoosh(); fart('small'); S.toots++; for (let k = 0; k < 14; k++) bubble(b[0] + R(-90, 90), b[1], 1); say(f.boot ? 'A royal flush!' : 'Gurgle… it’s blocked solid.'); }));
      return L; },
    draw(dt) { pic('toilet'); const f = F(), b = pt('toilet', 'bowl'); if (f.gotPlunger) pic('toilet__noplunger', ...xywh('toilet', 'noplunger')); if (Math.random() < .05) bubble(b[0] + R(-60, 60), b[1], f.boot ? 0 : 4); if (!f.boot && (S.plunges || sel === 'plunger')) pips(b[0], b[1] - 470, S.plunges, 4);
      if (X.plunge > 0) { X.plunge = Math.max(0, X.plunge - dt * 1.7); const u = Math.sin(X.plunge * Math.PI); cx.save(); cx.translate(b[0], b[1] - 150 + u * 70); cx.rotate(-.55); cx.drawImage(img.item_plunger, -230, -230, 460, 460); cx.restore(); } if (X.fly) { const t = T - X.fly.t; cx.save(); cx.translate(X.fly.from[0] + t * 60, X.fly.from[1] - 900 * t + 620 * t * t); cx.rotate(t * 9); cx.drawImage(img.item_boot, -150, -150, 300, 300); cx.restore(); } for (const [k, q] of pt('toilet', 'flames').entries()) candleGlow(...q, T, k, 100); },
  },
  roll: {
    down(p) { return p[1] > 380 ? { up(q, mv) { if (mv > 14 && q[1] > p[1] + 30) { pull(); return true; } } } : null; },
    spots() { const s = pt('roll', 'spare'), L = [hot('paper', 'Toilet roll', [260, 380, 820, 1040], pull)]; L.push(!S.got.ear ? hot('ear', 'Something behind the spare rolls', [s[0] + 20, s[1] - 120, 130], () => take('ear', s[0], s[1] - 120, 'An ear! It was resting on the spare rolls.')) : hot('spare', 'Spare rolls', [s[0], s[1], 170], 'Plenty more where that came from.')); return L; },
    draw(dt) {
      pic('roll'); const a = pt('roll', 'a'), b = pt('roll', 'b'), w = (b[0] - a[0]) * 1.02, x = a[0] - w * .01, y = a[1] + 46, h = 250, s = pt('roll', 'spare'); if (!S.got.ear) lying('ear', s[0] + 24, s[1] - 146, 170, { bob: 2 }); X.len = (X.len ?? S.pulls) + ((S.pulls) - (X.len ?? S.pulls)) * Math.min(1, dt * 7); X.roll = Math.max(0, (X.roll || 0) - dt * 2);
      const L = (.35 + X.len) * h; cx.save(); cx.beginPath(); cx.rect(0, y, 1080, 1500 - y); cx.clip(); cx.shadowColor = 'rgba(40,20,60,.35)'; cx.shadowBlur = 26; cx.shadowOffsetX = 10; cx.fillStyle = '#fdf6e6'; cx.fillRect(x, y - 20, w, L + 20); cx.shadowBlur = 0; cx.shadowOffsetX = 0;
      const say_ = ['THE END', '(not really)', 'PULL', 'MORE', 'LOADS MORE']; for (let k = 0; k < 6; k++) { const top = y + L - (k + 1) * h - .35 * h; if (top > 1500 || top + h < y) continue; cx.strokeStyle = '#d9cbb0'; cx.lineWidth = 3; cx.setLineDash([9, 8]); cx.beginPath(); cx.moveTo(x, top); cx.lineTo(x + w, top); cx.stroke(); cx.setLineDash([]); const c = x + w / 2; if (k < 5) text(say_[k], c, top + h / 2, k === 4 ? 34 : 42, '#8a6fb0', { rot: -.06, font: HAND, max: w * .86 }); else for (const [q, i] of ['boot', 'duck', 'plunger'].entries()) { cx.drawImage(img['item_' + i], c - 42, top + 4 + q * 80, 84, 84); } }
      const g = cx.createLinearGradient(x, 0, x + w, 0); g.addColorStop(0, 'rgba(90,60,120,.22)'); g.addColorStop(.2, 'rgba(255,255,255,0)'); g.addColorStop(.8, 'rgba(255,255,255,0)'); g.addColorStop(1, 'rgba(90,60,120,.26)'); cx.fillStyle = g; cx.fillRect(x, y, w, L); const q = cx.createLinearGradient(0, y, 0, y + 60); q.addColorStop(0, 'rgba(60,40,90,.4)'); q.addColorStop(1, 'rgba(60,40,90,0)'); cx.fillStyle = q; cx.fillRect(x, y, w, 60); cx.restore();
      if (S.pulls >= 6) { panel(c0() + w * .75, y + 30, 300, 300, 30, '#fff3da'); ['boot', 'duck', 'plunger'].forEach((i, k) => { cx.drawImage(img['item_' + i], c0() + w * .75 + 14 + k * 92, y + 92, 92, 92); text(k + 1, c0() + w * .75 + 60 + k * 92, y + 226, 52); }); } function c0() { return x + w / 2; }
    },
  },
  pipes: {
    spots() { const f = F(), [x, y, s] = board('pipes'), t = s / 4, k = pt('pipes', 'keyhole'); if (!f.cover) return [hot('cover', 'Metal cover', B('pipes', 'board'), () => { sfx.no(); say(turnOf('cover', ['Screwed on tight. The sign says DANGER: DO NOT BURP.', 'You can hear something hissing behind it.'])); })]; if (!f.valve) return [hot('stub', 'Pipes', B('pipes', 'board'), 'The pipes are all jumbled, and too stiff to turn. There’s a red stub where a valve wheel should go.', { valve() { lose('valve'); f.valve = 1; sfx.dial(); sparkle(...k); say('The wheel clicks on, and the pipes go loose. Tap one to turn it!'); save(); spots(); } })]; return Array.from({ length: 16 }, (_, i) => hot('p' + i, 'Pipe ' + (i + 1), [x + (i % 4) * t + 6, y + (i >> 2) * t + 6, x + (i % 4 + 1) * t - 6, y + ((i >> 2) + 1) * t - 6], () => turn(i))); },
    draw(dt) { const f = F(); pic('pipes'); if (X.spin) { X.spin.u = Math.max(0, X.spin.u - dt * 7); if (!X.spin.u) X.spin = null; } if (f.cover) { pic('pipes__off', ...xywh('pipes', 'off')); drawPipes(...board('pipes')); const k = pt('pipes', 'keyhole'); if (!f.valve) { cx.fillStyle = '#7a1f1a'; cx.beginPath(); cx.arc(...k, 34, 0, 7); cx.fill(); cx.fillStyle = '#e0453a'; cx.beginPath(); cx.arc(k[0] - 4, k[1] - 5, 26, 0, 7); cx.fill(); } } if (X.lid && T - X.lid < 1.2) { const t = T - X.lid, b = B('pipes', 'board'), c = mid(b), w = (b[2] - b[0]) * (1 - t * .3); cx.save(); cx.translate(c[0] - t * 500, c[1] - 300 * t + 1600 * t * t); cx.rotate(-t * 5); panel(-w / 2, -w / 2, w, w, 26, '#93d9c2', '#5fae96', 22); cx.restore(); } },
  },
  horn: {
    enter() { X.nt = T; },
    spots() { const f = F(), h = B('horn', 'horn'), L = [], g = pt('horn', 'feet'), m = 360; if (f.gus) L.push(hot('gus', 'Gus the zombie', [g[0] - 200, g[1] - m * 1.95, g[0] + 230, g[1]], gusTap, { booster() { run(async () => { lose('booster'); say('Glug, glug… “Ooh. Warm.”'); sfx.gulp(); await wait(1200); f.drunk = 1; sfx.rumble(); cam.shake = 10; await wait(600); X.nt = T; say(f.pipes ? 'Gus is boosted! Tap him when the needle is in the green. Three good ones should do it.' : 'Gus is boosted! But the pipes have to be joined up before he lets go.', 6000); }); }, fizz: () => nope('“Gus… does bottoms. Quibble… does tops.”') })); L.push(hot('horn', 'Golden horn', grow(h, 6), f.gus ? 'A golden horn, exactly as high as Gus’s bottom.' : 'A golden horn joined to the pipes. You’re meant to blow into it. But with what?'), hot('boardlink', 'Pipe board', B('horn', 'board'), () => { X.via = 1; go('pipes'); })); return L; },
    draw(dt) {
      const f = F(), g = pt('horn', 'feet'); pic('horn'); if (f.cover) { pic('horn__off', ...xywh('horn', 'off')); drawPipes(...board('horn')); } X.squeeze = Math.max(0, (X.squeeze || 0) - dt * 2); if (!f.gus) return; const st = X.squeeze > 0 || busy && f.drunk; if (f.drunk) shine(g[0], g[1] - 300, 380, .3 + .12 * Math.sin(T * 5), LIME); cast(st ? 'gus_side_strain' : 'gus_side', g[0] + 30 - (X.squeeze || 0) * 26 + (st ? Math.sin(T * 50) * 5 : 0), g[1], 360, { sy: 1 + Math.sin(T * 2) * .006 }); if (f.gus && !f.drunk && !busy && Math.floor(T * 60) % 420 === 200) toot(...pt('horn', 'mouth'), { n: 4, dx: -1, power: 80, size: 20 }, 'small');
      if (f.drunk && f.pipes) { const x = 300, y = 330, r = 210, n = X.stop ?? needle(), an = v => -Math.PI / 2 + v * 1.9; cx.save(); cx.shadowColor = 'rgba(20,10,40,.5)'; cx.shadowBlur = 30; cx.fillStyle = '#e8b23a'; cx.beginPath(); cx.arc(x, y, r + 26, 0, 7); cx.fill(); cx.shadowBlur = 0; cx.fillStyle = '#fff6df'; cx.beginPath(); cx.arc(x, y, r, 0, 7); cx.fill(); for (const [a, b, c] of [[-1, GREEN[0], '#f2c230'], [GREEN[0], GREEN[1], '#6fbf2c'], [GREEN[1], 1, '#e0453a']]) { cx.beginPath(); cx.arc(x, y, r - 34, an(a), an(b)); cx.lineWidth = 48; cx.strokeStyle = c; cx.stroke(); } text('PONG', x, y + 78, 44, '#7a5aa8'); cx.translate(x, y); cx.rotate(an(n) + Math.PI / 2); cx.fillStyle = '#2f1d4d'; cx.beginPath(); cx.moveTo(-13, 26); cx.lineTo(0, -r + 26); cx.lineTo(13, 26); cx.fill(); cx.beginPath(); cx.arc(0, 0, 25, 0, 7); cx.fill(); cx.restore(); pips(x, y + r + 74, S.hits, 3); }
    },
  },
  tub: {
    spots() { const f = F(), w = pt('tub', 'w'), L = []; [4, 3, 2, 1, 0].forEach(i => { const [x, y] = w[i]; L.push({ id: 'otter' + i, label: ['Otter with no paw', 'Otter with one ear', 'Otter with no tail', 'Otterbit', 'Otterbit'][i].replace(/^Otter .*/, s => f['fix' + i] ? 'Otterbit' : s), b: [x - 95, y - 270, x + 95, y + 14], act: otter(i) }); }); const d = pt('tub', 'duck'); if (!f.duck) L.push(hot('ducky', 'Rubber duck', [d[0], d[1] - 40, 80], 'The otters whisk the duck out of reach. “We’d throw it to you, but SOME of us are missing BITS!”')); L.push(hot('tub', 'Bath', B('tub', 'tub'), 'Bath night for the Otterbits. The water’s mostly fur.')); return L; },
    draw(dt) {
      pic('tub'); const f = F(), w = pt('tub', 'w'); for (const i of [1, 3, 2, 0, 4]) { const [x, y] = w[i], j = X['jump' + i] = Math.max(0, (X['jump' + i] || 0) - dt * 1.4), n = i === 0 && !f.fix0 ? 'otter0_paw' : i === 1 && !f.fix1 ? 'otter1_ear' : i === 2 && !f.fix2 ? 'otter2_tail' : 'otter' + i; cast(n, x, y + 105 - Math.sin(j * Math.PI) * 90 + Math.sin(T * 2 + i) * 5, 360, { below: y, rot: Math.sin(T * 1.7 + i * 2) * .05 }); cx.save(); cx.fillStyle = 'rgba(255,255,255,.92)'; for (let k = 0; k < 7; k++) { cx.beginPath(); cx.arc(x + (k - 3) * 25 + Math.sin(T + k) * 2, y + 4 + (k % 2) * 7, 17 + (k * 7 + i) % 9, 0, 7); cx.fill(); } cx.restore(); }
      const d = pt('tub', 'duck'); if (!f.duck) { if (X.duckFly) { const t = T - X.duckFly; lying('duck', d[0] + (540 - d[0]) * t, d[1] - 40 + 500 * t * t - 700 * t, 170 + t * 200, { rot: t * 7 }); } else lying('duck', d[0], d[1] - 44, 170); } if (Math.random() < .06) { const x = R(150, 760); bubble(x, w[0][1] + R(-10, 40), 1); if (Math.random() < .08) fart('squeak'); }
    },
  },
  shower: {
    spots() { return [hot('curtain', 'Shower curtain', B('shower', 'curtain'), sing, { '*': () => nope('“I’m in the SHOWER, dear. Whatever it is, it can wait.”') }), hot('hat', 'Hat', [...pt('shower', 'hat'), 170], 'Madam Mildew never takes her hat off. She just adds a shower cap.')]; },
    draw() { pic('shower'); if (X.curtain) pic('shower__open', ...xywh('shower', 'open')); else { const m = pt('shower', 'mouth'); if (Math.random() < .1) steam(m[0] + R(-240, 240), 520); if (X.notes > T && Math.random() < .13) add({ k: 'txt', s: Math.random() < .5 ? '♪' : '♫', x: m[0] + R(-120, 120), y: 480, vx: R(-40, 40), vy: -120, r: 74, c: ['#ffd0ee', '#d6f56b', '#ffe08a'][Math.random() * 3 | 0], life: 1.5 }); } },
  },
  sink: {
    spots() { const f = F(), m = pt('sink', 'mug'), g = pt('sink', 'glass'), t = pt('sink', 'glasstop'), i0 = pt('sink', 'mirror'), L = [0, 1, 2].map(i => { const [x, y] = pt('sink', 'spout')[i], r = META.sink.cut['squirt' + i]; return hot('squirt' + i, ['Red bottle: ketchup', 'Yellow bottle: custard', 'Blue bottle: swamp water'][i], r, () => squirt(i)); }); if (!S.got.paw) L.push(hot('paw', 'Toothbrush mug', [m[0], m[1] - 40, 110], () => take('paw', m[0], m[1] - 60, 'That’s not a toothbrush. It’s a paw!'))); else L.push(hot('mug', 'Toothbrush mug', [m[0], m[1], 90], 'One purple toothbrush. The bristles have given up.')); if (!f.boost) L.push(hot('glass', 'Glass', [g[0] - 70, t[1] - 20, g[0] + 70, g[1] + 30], () => { if (!S.mix.length) return say('An empty glass. Four lines on the side. What goes in it?'); S.mix = []; sfx.plop(); save(); say('You tip it down the sink. Start again!'); })); L.push(hot('basin', 'Basin', [...pt('sink', 'basin'), 130], () => { sfx.glug(); say('Drip. Drip. Prrp. Even the tap’s doing it.'); fart('squeak'); S.toots++; }), hot('mirror', 'Mirror', [i0[0] - 230, i0[1] - 260, i0[0] + 230, i0[1] + 240], ['You look great. A bit green, but great.', 'The mirror is cracked. It must have seen Gus.'])); return L; },
    draw(dt) {
      pic('sink'); const f = F(), m = pt('sink', 'mug'); if (!S.got.paw) lying('paw', m[0] + 4, m[1] - 74, 210, { bob: 0, rot: Math.sin(T * 3) * .12 }); if (!f.boost) { const [x, y] = pt('sink', 'glass'), t = pt('sink', 'glasstop'), h = y - t[1], w = 62, n = S.mix.length - (X.pour && T - X.pour.t < .35 ? 1 - (T - X.pour.t) / .35 : 0); cx.save(); if (n > 0) { cx.fillStyle = blend(S.mix); cx.beginPath(); cx.moveTo(x - w * .78, y); cx.lineTo(x - w * (.78 + .2 * n / 4), y - h * .88 * n / 4); cx.lineTo(x + w * (.78 + .2 * n / 4), y - h * .88 * n / 4); cx.lineTo(x + w * .78, y); cx.fill(); } cx.lineWidth = 8; cx.strokeStyle = 'rgba(235,255,255,.85)'; cx.fillStyle = 'rgba(220,245,255,.18)'; cx.beginPath(); cx.moveTo(x - w, t[1]); cx.lineTo(x - w * .8, y); cx.lineTo(x + w * .8, y); cx.lineTo(x + w, t[1]); cx.fill(); cx.stroke(); cx.lineWidth = 4; for (let k = 1; k < 4; k++) { cx.beginPath(); cx.moveTo(x - w * .9, y - h * .88 * k / 4); cx.lineTo(x - w * .5, y - h * .88 * k / 4); cx.stroke(); } cx.restore(); }
      for (const i of [0, 1, 2]) { const q = X['sq' + i] = Math.max(0, (X['sq' + i] || 0) - dt * 3); spr('sink', 'squirt' + i, { sy: 1 - Math.sin(q * Math.PI) * .12, sx: 1 + Math.sin(q * Math.PI) * .08 }); } if (X.pour && T - X.pour.t < .4) { const [x, y] = pt('sink', 'spout')[X.pour.i], g = pt('sink', 'glass'); cx.save(); cx.strokeStyle = `rgb(${COL[X.pour.i]})`; cx.lineWidth = 17; cx.lineCap = 'round'; cx.beginPath(); cx.moveTo(x, y); cx.quadraticCurveTo((x + g[0]) / 2, y - 60, g[0], g[1] - 30); cx.stroke(); cx.restore(); }
    },
  },
  cabinet: {
    spots() { const f = F(); if (f.cab) { const L = []; for (const i of ['soap', 'fizz']) if (!S.got[i]) L.push(hot(i, ITEMS[i][0], [...pt('cabinet', i), 120], () => take(i, ...pt('cabinet', i)))); L.push(hot('in', 'Open cabinet', B('cabinet', 'door'), L.length ? 'Ooh, supplies.' : 'Only a jar of toenails left. You leave it.')); return L; } const d = pt('cabinet', 'dial'); return [0, 1, 2].map(i => hot('dial' + i, `Number ${i + 1}: ${S.dial[i]}`, [d[i][0], d[i][1], 95], () => dial(i))).concat([hot('door', 'Cabinet', B('cabinet', 'door'), () => { sfx.no(); say('Locked. A pair of brass scales, and three numbers to set. Three things to weigh?'); })]); },
    draw(dt) { pic('cabinet'); if (F().cab) { pic('cabinet__open', ...xywh('cabinet', 'open')); for (const i of ['soap', 'fizz']) if (!S.got[i]) { const [x, y] = pt('cabinet', i); lying(i, x, y - 60, 230, { shadow: 1 }); } } else { const d = pt('cabinet', 'dial'), [a, b] = pt('cabinet', 'dialw'); for (let i = 0; i < 3; i++) { X['d' + i] = Math.max(0, (X['d' + i] || 0) - dt * 6); wheel(...d[i], Math.abs(b[0] - a[0]), Math.abs(b[1] - a[1]), S.dial[i], X['d' + i]); } } candleGlow(...pt('cabinet', 'flames')[0], T, 2, 120); },
  },
  scales: {
    spots() { return [hot('scales', 'Bathroom scales', B('scales', 'scales'), () => { X.on = { i: null, t: T }; sfx.no(); say(turnOf('sc', ['You step on. The scales say: “One at a time, please.” Rude!', 'The scales say you weigh exactly one apprentice.'])); }, { '*': weigh })]; },
    draw() { pic('scales'); const p = pt('scales', 'plate'), a = pt('scales', 'd0'), b = pt('scales', 'd1'), on = X.on && T - X.on.t < 6 ? X.on : null; if (on && on.i) { const t = Math.min(1, (T - on.t) * 4); lying(on.i, p[0], p[1] - 70 - (1 - t) * 300, 330, { bob: 0, shadow: 1 }); } const x = (a[0] + b[0]) / 2, y = (a[1] + b[1]) / 2; cx.save(); cx.shadowColor = '#b6ff3c'; cx.shadowBlur = 20; text(on ? on.i ? WEIGHT[on.i] : 'RUDE' : '- -', x, y + 4, Math.abs(b[1] - a[1]) * .95, '#c9ff5a', { font: 'ui-monospace, Menlo, monospace' }); cx.restore(); },
  },
  hamper: {
    spots() { const f = F(), r = pt('hamper', 'rim'), c = pt('hamper', 'face'), b = META.hamper.cut.gus; return f.gus ? [hot('hamper', 'Laundry basket', [r[0] - 270, r[1] - 60, r[0] + 270, r[1] + 460], 'Empty, apart from one sock. You leave the sock.')] : [hot('gus', 'Gus, stuck in the laundry basket', [b[0], b[1], b[2], r[1] + 420], tug, { soap: soapy, booster: () => nope('Not while he’s in there! Think of the laundry.'), fizz: () => nope('“Gus… does bottoms. Quibble… does tops.”') })]; },
    draw(dt) { const f = F(), r = pt('hamper', 'rim'); pic('hamper'); if (!f.gus) { X.tug = Math.max(0, (X.tug || 0) - dt * 1.8); const u = Math.sin(X.tug * Math.PI), o = X.out ? (T - X.out) * 2600 : 0; spr('hamper', 'gus', { dy: -u * 34 - S.tugs * 16 - o, sy: 1 + u * .06, rot: Math.sin(T * 1.6) * .012 + (X.out ? (T - X.out) * 2 : 0) }); if (f.soaped) { if (Math.random() < .12) add({ k: 'bub', x: r[0] + R(-220, 220), y: r[1] - R(0, 160), r: 9, gr: 14, vy: -50, life: 1.4, c: '#fff', f: 'rgba(255,200,230,.35)' }); pips(r[0], 130, S.tugs, 3); } } },
  },
  quibble: {
    spots() { const f = F(), c = META.quibble.cut.sit, t = pt('quibble', 'tail'), L = [hot('quib', 'Quibble the zombie quokka', c, () => { const m = pt('quibble', 'mouth'); if (f.cover && Math.random() < .6) burp(m[0], m[1]); else sfx.talk(6); say(turnOf('q', f.cover ? ['“Do pardon me. That was only a small one.”', '“I feel ten years younger. I’m still 143.”'] : ['“Good evening. Quibble. Zombie quokka. Charmed.”', '“I’d help, but I’ve a burp stuck. It’s been in there since 1893.”', '“Something fizzy would shift it. But the fizz is locked away. Doctor’s orders.”'])); }, { fizz: gulp, booster: () => nope('“A drink for BOTTOMS? No, no. I’m strictly a top-end quokka.”') })]; if (!S.got.tail) L.unshift(hot('tail', 'Odd towel', [t[0], t[1], 130], () => take('tail', t[0], t[1], 'That isn’t a towel. It’s a tail! It wags hello.'))); L.push(hot('towel', 'Towels', [60, 60, 1020, 640], 'Clean towels. It’s the most frightening thing in this room.')); return L; },
    draw() { pic('quibble'); if (S.got.tail) pic('quibble__notail', ...xywh('quibble', 'notail')); const c = META.quibble.cut.sit, s = pt('quibble', 'seat'), w = 1 + .1 * (X.swell || 0); if (X.q) cast(X.q === 'burp' ? 'quib_burp' : 'quib_puff', s[0], s[1] + 18, 500, { sx: w, sy: w, shadow: 0 }); else cast('quib', s[0], s[1] + 18, 500, { sy: 1 + Math.sin(T * 1.8) * .01, shadow: 0 }); if (!F().cover && Math.floor(T * 60) % 380 === 100 && !busy) { belch('hic'); word('hic!', s[0] - 120, s[1] - 520, 56, '#ffe08a'); } },
  },
  door: {
    spots() { return [hot('door', 'Bathroom door', B('door', 'door'), () => { sfx.no(); say(turnOf('door', ['OCCUPIED, says the lock. There’s nobody else in here. It’s just being difficult.', 'The lock runs on gas pressure. A copper pipe runs into it from the board by the horn.', 'The needle points to PONG: NONE. It wants a LOT more.'])); })]; },
    draw() { pic('door'); const d = pt('door', 'dial'), a = X.blow ? 2.2 + Math.sin(T * 40) * .3 : -2.2 + S.hits * 1.1; if (X.blow) shine(d[0], d[1], 420, .8, LIME); cx.save(); cx.translate(...d); cx.fillStyle = '#fbf3dc'; cx.beginPath(); cx.arc(0, 0, 74, 0, 7); cx.fill(); for (const [p, q, c] of [[-2.2, 0, '#f2c230'], [0, 1.4, '#e08a2a'], [1.4, 2.3, '#6fbf2c']]) { cx.beginPath(); cx.arc(0, 0, 58, p - Math.PI / 2, q - Math.PI / 2); cx.lineWidth = 16; cx.strokeStyle = c; cx.stroke(); } cx.rotate(a); cx.fillStyle = '#c8302a'; cx.beginPath(); cx.moveTo(-6, 10); cx.lineTo(0, -58); cx.lineTo(6, 10); cx.fill(); cx.restore(); text('OCCUPIED', ...pt('door', 'sign'), 34, '#fff'); },
  },
};

export default {
  id: 'loo', name: 'The Loo of Doom', base: 'art/loo/', meta: META, items: ITEMS, hints: HINTS, cast: [...GANG, 'otter0_paw', 'otter1_ear', 'otter2_tail'],
  fresh: { pulls: 0, plunges: 0, dial: [0, 0, 0], mix: [], tugs: 0, turns: START, hits: 0 },
  intro: '<h2>Occupied!</h2><p>You only came in to wash your hands. Now the <b>bathroom door</b> says it’s OCCUPIED, and it won’t let you out.</p><p><b>Gus</b> is stuck in the laundry. <b>Quibble</b> the zombie quokka has a burp he can’t shift. And there are <b>otters</b> in the bath. Most of their bits are still on.</p>', okText: 'Hold my nose',
  welcome: 'Welcome back. You can smell it from here.', won: ['Flushed with success!', 'The door has blown clean off, and it’s apologising to everyone. King Flush salutes you.', 'Tap everyone. Especially Gus.'],
  sky: ['#1a1140', '#3a2a7a', '#241238'],
  zones: () => { const f = F(), L = [['toilet', 'Royal toilet'], ['roll', 'Toilet roll'], ['pipes', 'Board on the wall'], ['horn', f.gus ? 'Gus and the golden horn' : 'Golden horn'], ['tub', 'Bath full of otters'], ['shower', 'Shower curtain'], ['sink', 'Sink'], ['cabinet', 'Purple cabinet'], ['scales', 'Pink scales'], ['hamper', f.gus ? 'Laundry basket' : 'Gus in the laundry basket'], ['quibble', 'Quibble'], ['door', 'Door']]; return L; },
  views: V, pictures() { },
  swaps: f => [['plunger', f.gotPlunger], ['cover', f.cover], ['cab', f.cab], ['gus', f.gus], ['gus2', f.gus], ['tail', S.got.tail]],
  over(i, m, f) {
    m.pt.flames.forEach((q, k) => (k < 2 ? m.vis.N : m.vis.S) && candleGlow(...q, T, k, 40)); const n = Math.floor(T * 60); if (n % 9 === 0 && Math.random() < .5) bubble(m.pt.tub[0] + R(-70, 70), m.pt.tub[1] - 10, 1); if (n % 260 === 0) add({ k: 'txt', s: '♪', x: m.pt.tub[0] + 60, y: m.pt.tub[1] - 260, vx: 12, vy: -40, r: 34, c: '#ffd0ee', life: 2 });
    if (!f.gus && n % 300 === 40) add({ k: 'txt', s: 'help…', x: m.pt.gus[0], y: m.pt.gus[1] - 40, vy: -30, r: 26, c: '#d6f56b', life: 1.8 }); if (f.gus && n % 330 === 60) gas(...m.pt.bum, { n: 4, power: 50, size: 14, dx: 0, dy: -1 }); if (!f.cover && n % 380 === 100) add({ k: 'txt', s: 'hic!', x: m.pt.quib[0], y: m.pt.quib[1] - 30, vy: -34, r: 26, c: '#ffe08a', life: 1.4 });
  },
  end: party({ at: { gus: [330, 1330, 330], quib: [800, 1370, 380], otters: [[130, 1180, 330], [560, 1150, 320], [690, 1190, 330], [960, 1190, 330], [520, 1420, 360]], mildew: [420, 1040, 260] }, behind() { pic('out'); if (Math.random() < .12) { const d = pt('out', 'door'); gas(d[0] + R(-120, 120), d[1] + R(-100, 200), { n: 1, power: 60, size: 40 }); } } }),
};
