// Every sound in the game is synthesised here. No audio files.
let ac, master, music, wet, muted = false, musicOn = true;
export const toadNotes = [196.0, 220.0, 246.94, 261.63, 293.66, 329.63]; // do re mi fa so la, starting on G: low enough to be rude, high enough for a phone speaker

export function setMuted(m) { muted = m; if (master) master.gain.setTargetAtTime(m ? 0 : .9, ac.currentTime, .03); }
export function unlock() {            // call from a tap: iPhones only start audio from one
  if (!ac) {
    const C = window.AudioContext || window.webkitAudioContext; if (!C) return;
    ac = new C(); master = ac.createGain(); master.gain.value = muted ? 0 : .9;
    const comp = ac.createDynamicsCompressor(); master.connect(comp); comp.connect(ac.destination);
    wet = ac.createConvolver(); const n = ac.sampleRate * 1.4 | 0, b = ac.createBuffer(2, n, ac.sampleRate);
    for (let c = 0; c < 2; c++) { const d = b.getChannelData(c); for (let i = 0; i < n; i++) d[i] = (Math.random() * 2 - 1) * (1 - i / n) ** 3; }
    wet.buffer = b; const wg = ac.createGain(); wg.gain.value = .22; wet.connect(wg); wg.connect(master);
    music = ac.createGain(); music.gain.value = .5; music.connect(master); music.connect(wet);
    loop();
  }
  if (ac.state !== 'running') ac.resume().catch(() => {});
}
export function suspend(on) { if (ac) on ? ac.suspend().catch(() => {}) : ac.resume().catch(() => {}); }
const ready = () => ac && !muted && ac.state === 'running';

// ---- the star of the show
function fartBuffer({ dur = .6, f0 = 95, f1 = 70, wob = .05, rasp = .5, wetness = .1, sputter = 0 }) {
  const sr = ac.sampleRate, n = dur * sr | 0, b = ac.createBuffer(1, n, sr), d = b.getChannelData(0);
  let ph = 0, amp = 1, j = 0, jt = 0, gate = 1, gt = 1;
  for (let i = 0; i < n; i++) {
    const t = i / sr, u = i / n;
    if (i % 220 === 0) jt = (Math.random() * 2 - 1); j += (jt - j) * .004;
    const f = (f0 + (f1 - f0) * u) * (1 + wob * Math.sin(t * 38) + j * wob * 2.2);
    ph += f / sr;
    if (ph >= 1) { ph -= 1; amp = 1 - rasp * Math.random() * .8; if (sputter && Math.random() < sputter * u) gt = .05; else gt = 1; }
    gate += (gt - gate) * .02;
    const p = ph, flap = Math.exp(-p * 5.5) * Math.sin(p * 15.7) * 1.25 - .32 * Math.exp(-((p - .55) ** 2) * 60);
    const env = Math.min(1, t / .012) * Math.min(1, (dur - t) / (dur * .22)) * (.82 + .18 * Math.sin(t * 23));
    d[i] = (flap * amp + (Math.random() * 2 - 1) * wetness * (p < .35 ? 1 : .25)) * env * gate;
  }
  return b;
}
const CURVE = Float32Array.from({ length: 1025 }, (_, i) => Math.tanh((i / 512 - 1) * 3.2) * .8);   // adds the upper buzz that small speakers can play
function playFart(o, when = 0, vol = 1) {
  const t = ac.currentTime + when, s = ac.createBufferSource(); s.buffer = fartBuffer(o);
  const a = ac.createBiquadFilter(), p = ac.createBiquadFilter(), g = ac.createGain();
  const sh = ac.createWaveShaper(); sh.curve = CURVE; a.type = 'lowpass'; a.Q.value = 1.2; a.frequency.setValueAtTime(o.bright || 1500, t); a.frequency.linearRampToValueAtTime((o.bright || 1500) * 1.25 * .6, t + (o.dur || .6));
  p.type = 'peaking'; p.frequency.value = Math.max(420, (o.f0 || 95) * 3.2); p.gain.value = 9; p.Q.value = 1.4; g.gain.value = vol;
  s.connect(sh); sh.connect(p); p.connect(a); a.connect(g); g.connect(master); g.connect(wet); s.start(t);
}
const R = (a, b) => a + Math.random() * (b - a);
export function fart(kind = 'small') {
  if (!ready()) return;
  if (kind === 'small') { const f = R(85, 165); playFart({ dur: R(.22, .6), f0: f, f1: f * R(.65, 1.35), wob: R(.03, .09), rasp: .5, wetness: R(.04, .18), sputter: Math.random() < .4 ? .3 : 0, bright: R(1100, 2200) }); }
  if (kind === 'squeak') { const f = R(330, 480); playFart({ dur: R(.25, .5), f0: f, f1: f * R(1.2, 1.7), wob: .05, rasp: .25, wetness: .02, bright: 2600 }, 0, .55); }
  if (kind === 'witch') { playFart({ dur: .85, f0: 210, f1: 92, wob: .07, rasp: .5, wetness: .12, sputter: .3 }); }
  if (kind === 'big') { playFart({ dur: 1.5, f0: 84, f1: 58, wob: .1, rasp: .6, wetness: .2, sputter: .25, bright: 1700 }); playFart({ dur: .35, f0: 120, f1: 180, rasp: .3 }, 1.55, .7); }
  if (kind === 'grand') {
    playFart({ dur: .5, f0: 210, f1: 300, rasp: .2, bright: 2400 }, 0, .5); playFart({ dur: 4.4, f0: 70, f1: 42, wob: .13, rasp: .65, wetness: .28, bright: 1900 }, .55, 1.2);
    playFart({ dur: 4.0, f0: 141, f1: 88, wob: .11, rasp: .6, wetness: .1, bright: 1300 }, .75, .55); boom(.55, 4.2);
    [0, .2, .36, .62].forEach((d, i) => playFart({ dur: .13 + i * .05, f0: 130 + i * 40, f1: 170 + i * 60, rasp: .3 }, 5.05 + d, .7));
  }
}
// ---- and the other end: belches. A buzzing throat pushed through two moving mouth shapes.
function playBelch({ dur = .5, f0 = 88, f1 = 62, rough = .5, open = 1 }, when = 0, vol = 1) {
  const sr = ac.sampleRate, n = dur * sr | 0, b = ac.createBuffer(1, n, sr), d = b.getChannelData(0); let ph = 0, j = 0, jt = 0, amp = 1;
  for (let i = 0; i < n; i++) { const u = i / n, t = i / sr; if (i % 180 === 0) jt = Math.random() * 2 - 1; j += (jt - j) * .008; ph += (f0 + (f1 - f0) * u + Math.sin(u * 9) * 9) * (1 + j * .22 * rough) / sr; if (ph >= 1) { ph -= 1; amp = 1 - rough * Math.random() * .75; } d[i] = ((Math.exp(-ph * 7) - .14) * amp + (Math.random() * 2 - 1) * .07) * Math.min(1, t / .02) * Math.min(1, (1 - u) / .25) * (.78 + .22 * Math.sin(t * 41)); }
  const t = ac.currentTime + when, s = ac.createBufferSource(), g = ac.createGain(), sh = ac.createWaveShaper(); s.buffer = b; sh.curve = CURVE; g.gain.value = vol * 1.5; s.connect(sh);
  for (const [a, z, q, v] of [[380, 760 * open, 5, 1], [950, 1250 * open, 7, .7], [2300, 2500, 6, .22]]) { const f = ac.createBiquadFilter(), k = ac.createGain(); f.type = 'bandpass'; f.Q.value = q; f.frequency.setValueAtTime(a, t); f.frequency.linearRampToValueAtTime(z, t + dur * .35); f.frequency.linearRampToValueAtTime(a * .85, t + dur); k.gain.value = v; sh.connect(f); f.connect(k); k.connect(g); }
  g.connect(master); g.connect(wet); s.start(t);
}
export function belch(kind = 'small') {
  if (!ready()) return;
  if (kind === 'small') { const f = R(85, 130); playBelch({ dur: R(.3, .55), f0: f, f1: f * R(.6, .85), rough: R(.3, .7) }); }
  if (kind === 'hic') playBelch({ dur: .13, f0: 240, f1: 330, rough: .1, open: 1.3 }, 0, .7);
  if (kind === 'big') { playBelch({ dur: .16, f0: 130, f1: 110 }, 0, .6); playBelch({ dur: 1.9, f0: 92, f1: 50, rough: .8, open: 1.1 }, .2, 1.25); playBelch({ dur: .3, f0: 74, f1: 96, rough: .5 }, 2.15, .6); boom(.2, 1.4); }
  if (kind === 'mega') { playBelch({ dur: 3.6, f0: 104, f1: 40, rough: .9, open: 1.2 }, 0, 1.4); playBelch({ dur: 3.4, f0: 66, f1: 46, rough: .7 }, .1, .9); boom(0, 3.4); }
}
export function toadToot(i) { if (ready()) { const f = toadNotes[i]; playFart({ dur: .46, f0: f * .97, f1: f * 1.01, wob: .012, rasp: .18, wetness: .05, bright: 2300 }, 0, .95); tone(f * 2, .3, 'triangle', .07); } }

// ---- everything else
function tone(f, dur = .3, type = 'sine', vol = .2, when = 0, to, out = master) {
  if (!ac) return; const t = ac.currentTime + when, o = ac.createOscillator(), g = ac.createGain();
  o.type = type; o.frequency.setValueAtTime(f, t); if (to) o.frequency.exponentialRampToValueAtTime(to, t + dur);
  g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(vol, t + .008); g.gain.exponentialRampToValueAtTime(.0008, t + dur);
  o.connect(g); g.connect(out); if (out === master) g.connect(wet); o.start(t); o.stop(t + dur + .02);
}
function noise(dur, freq, vol, when = 0, type = 'bandpass', q = 1, to) {
  const t = ac.currentTime + when, n = dur * ac.sampleRate | 0, b = ac.createBuffer(1, n, ac.sampleRate), d = b.getChannelData(0);
  for (let i = 0; i < n; i++) d[i] = Math.random() * 2 - 1;
  const s = ac.createBufferSource(), f = ac.createBiquadFilter(), g = ac.createGain(); s.buffer = b; f.type = type; f.Q.value = q;
  f.frequency.setValueAtTime(freq, t); if (to) f.frequency.exponentialRampToValueAtTime(to, t + dur);
  g.gain.setValueAtTime(vol, t); g.gain.exponentialRampToValueAtTime(.001, t + dur); s.connect(f); f.connect(g); g.connect(master); g.connect(wet); s.start(t);
}
function boom(when, dur) { noise(dur, 90, .9, when, 'lowpass', .7, 40); tone(48, dur, 'sine', .5, when, 30); }
const N = m => 440 * 2 ** ((m - 69) / 12);
export const sfx = new Proxy({
  tap() { tone(520, .07, 'triangle', .12); },
  no() { tone(180, .13, 'square', .05); tone(140, .18, 'square', .05, .1); },
  pick() { [72, 76, 79, 84].forEach((m, i) => tone(N(m), .25, 'triangle', .15, i * .055)); },
  open() { noise(.35, 700, .25, 0, 'bandpass', 2, 250); tone(95, .22, 'triangle', .3, .22); [67, 71, 74, 79, 83].forEach((m, i) => tone(N(m), .5, 'triangle', .13, .3 + i * .08)); },
  dial() { noise(.05, 2400, .22); tone(310, .05, 'square', .04); },
  glug(i = 0) { tone(240 + i * 40, .14, 'sine', .3, 0, 420 + i * 60); tone(300 + i * 40, .12, 'sine', .2, .1, 560 + i * 60); },
  cloth() { noise(.4, 1500, .18, 0, 'bandpass', .8, 500); },
  chime(i) { tone(toadNotes[i] * 4, 1.1, 'sine', .22); tone(toadNotes[i] * 8, .6, 'sine', .07); },
  whoosh() { noise(.7, 300, .4, 0, 'bandpass', 1, 1800); },
  sizzle() { noise(2.2, 5200, .14, 0, 'highpass', .6); for (let i = 0; i < 9; i++) tone(R(700, 1500), .06, 'sine', .08, i * .22, R(1500, 2400)); },
  ignite() { noise(1.1, 200, .7, 0, 'lowpass', .8, 900); tone(80, .7, 'sine', .3, 0, 160); },
  plop() { tone(620, .16, 'sine', .35, 0, 130); noise(.14, 900, .2, .06); },
  stir() { noise(.6, 420, .25, 0, 'bandpass', 3, 260); for (let i = 0; i < 4; i++) tone(R(180, 420), .1, 'sine', .14, i * .11, R(420, 700)); },
  munch() { for (let i = 0; i < 6; i++) { noise(.09, R(900, 1900), .35, i * .24, 'bandpass', 1.5); tone(R(120, 160), .07, 'square', .06, i * .24); } },
  gulp() { for (let i = 0; i < 4; i++) tone(260 - i * 22, .16, 'sine', .4, i * .27, 120); },
  giggle() { [0, .13, .26, .39, .6, .73, .86].forEach((t, i) => tone(R(560, 720) - (i % 4) * 45, .1, 'triangle', .22, t, R(430, 520))); },
  groan() { const t = ac.currentTime, o = ac.createOscillator(), f = ac.createBiquadFilter(), g = ac.createGain(); o.type = 'sawtooth'; o.frequency.setValueAtTime(92, t); o.frequency.linearRampToValueAtTime(118, t + .35); o.frequency.linearRampToValueAtTime(74, t + 1.05); f.type = 'bandpass'; f.Q.value = 5; f.frequency.setValueAtTime(420, t); f.frequency.linearRampToValueAtTime(820, t + .4); f.frequency.linearRampToValueAtTime(380, t + 1.05); g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(.55, t + .1); g.gain.linearRampToValueAtTime(0, t + 1.1); o.connect(f); f.connect(g); g.connect(master); o.start(t); o.stop(t + 1.15); },
  talk(n = 5) { for (let i = 0; i < n; i++) tone(R(75, 115), .13, 'sawtooth', .11, i * .13, R(70, 100)); },
  snore() { noise(.9, 260, .13, 0, 'bandpass', 5, 420); noise(1.0, 900, .05, 1.0, 'bandpass', 4, 500); },
  rumble() { for (let i = 0; i < 7; i++) tone(R(42, 75), .28, 'sawtooth', .16, i * .2, R(35, 60)); },
  tick() { tone(1500, .03, 'square', .05); }, crack() { noise(.25, 1200, .8, 0, 'lowpass', .7, 200); boom(.02, .8); },
  cuckoo() { tone(N(79), .2, 'triangle', .25); tone(N(75), .35, 'triangle', .25, .24); noise(.06, 1800, .2, .6); },
  star() { tone(N(84 + (Math.random() * 6 | 0)), .3, 'sine', .14); }, bat() { tone(2100, .07, 'square', .04, 0, 2900); tone(2300, .07, 'square', .04, .1, 3100); },
  pop() { tone(300, .09, 'sine', .4, 0, 900); },
  win() { [60, 64, 67, 72, 76, 79, 84, 79, 84].forEach((m, i) => { tone(N(m), .5, 'triangle', .2, i * .12); tone(N(m - 12), .4, 'square', .04, i * .12); }); },
}, { get: (o, k) => (...a) => { if (ready() && o[k]) o[k](...a); } });

// ---- sneaky background tune: plucked bass and tiptoe melody, made up for this game
export function setMusic(on) { musicOn = on; if (music) music.gain.setTargetAtTime(on ? .5 : 0, ac.currentTime, .4); }
function loop() {
  const bass = [38, 0, 45, 0, 38, 0, 44, 45, 36, 0, 43, 0, 36, 0, 42, 43, 34, 0, 41, 0, 34, 0, 41, 40, 33, 0, 40, 0, 33, 45, 43, 40];
  const mel = [62, 65, 0, 69, 0, 68, 69, 0, 60, 64, 0, 67, 0, 66, 67, 0, 58, 62, 0, 65, 0, 69, 68, 65, 61, 0, 64, 0, 57, 0, 0, 0];
  let i = 0, next = ac.currentTime + .3;
  setInterval(() => {
    if (ac.state !== 'running') { next = ac.currentTime + .2; return; }
    if (next < ac.currentTime - .5) next = ac.currentTime + .1;
    while (next < ac.currentTime + .35) {
      const w = next - ac.currentTime, bar = Math.floor(i / 32) % 4, k = i % 32;
      if (musicOn && !muted) { if (bass[k]) tone(N(bass[k]), .32, 'triangle', .2, w, 0, music); if (mel[k] && bar % 2) tone(N(mel[k] + (bar === 3 ? 12 : 0)), .16, 'triangle', .1, w, 0, music); if (k % 4 === 2) tone(3200, .02, 'square', .008, w, 0, music); }
      next += .21; i++;
    }
  }, 100);
}
