// Room 3, start to finish, wrong moves included.
import { G, D, S, F, wait, ok, until, idle, tapAt, tap, hold, use, goto, ev, reload } from '../autoplay.js';
async function view(v) { await goto(v); if (G().view !== v) throw new Error(`wanted ${v}, got ${G().view}`); }
const pt = (v, n) => G().pt(v, n);
async function press(at, sec) { const p = G().toCss(...at); ev('pointerdown', ...p); const t = G().T; await until(() => G().T - t >= sec || !G().X.hold, 9000, 'holding'); ev('pointerup', ...p); await wait(80); }
export default {
  async wrongFirst() { await view('altar'); await tap('drawer'); ok(!F().candles, 'altar stays shut'); await view('organ'); await tap('stops'); await tap('keys'); ok(!F().stops, 'panel stays locked'); await view('coffin'); await tap('gus'); await view('quibble'); await tap('quib'); await view('door'); await tap('face'); await tap('nose', 0, 60); await view('bench'); await tap('bench'); await view('window'); await tap('window'); await view('tony'); await tap('skull'); await view('urn'); await tap('legs'); await tap('urn', -100, 200); },
  async candles() { await view('altar'); for (const i of [0, 2, 3]) await tap('candle' + i); await until(() => F().candles, 4000, 'candles'); await idle(); await tap('net'); ok(S().inv.includes('net'), 'all five lit, took the net'); },
  async teeth() { await view('rug'); await hold('net'); for (let k = 0; k < 30 && !F().gotTeeth; k++) { await until(() => G().X.tp && G().X.tp.t > .62, 4000, 'teeth land'); if (G().sel !== 'net') await hold('net'); await tapAt(...G().toCss(G().X.tp.x, G().X.tp.y)); await wait(200); await idle(); } ok(F().gotTeeth && S().inv.includes('teeth'), 'caught the teeth'); },
  async mildew() { await view('urn'); await use('teeth', 'legs'); await until(() => S().inv.includes('opener'), 12000, 'opener'); ok(F().mildew, 'witch is out, got the opener'); },
  async stonesWrong() { await view('plaques'); await tap('niche'); await tap('plaque3'); await tap('plaque0'); await idle(); ok(!S().order.length, 'wrong order goes dark'); },
  async stones() { for (const i of [3, 1, 4, 0, 2]) await tap('plaque' + i); await until(() => F().plaques, 4000, 'stones'); await idle(); await wait(200); await tap('peas'); ok(S().inv.includes('peas'), 'oldest first, took the peas'); },
  reload,
  async potWrong() { await view('tomb'); await tap('pot1'); await until(() => G().X.asking, 12000, 'shuffled'); const k = G().X.at[1]; await tap('pot' + k); ok(!S().cups, 'empty pot wins nothing'); },
  async pots() { for (let n = 1; n <= 3; n++) { await tap('pot0'); await until(() => G().X.asking, 14000, 'shuffled'); await tap('pot' + G().X.at[0]); await idle(); ok(S().cups === n, `found it ${n}`); } ok(S().inv.includes('bone'), 'won the arm'); },
  async arm() { await view('tony'); await use('bone', 'skull'); await until(() => S().inv.includes('okey'), 6000, 'key'); ok(F().arm, 'arm fitted, got the key'); },
  async organ() { await view('organ'); await use('okey', 'stops'); await until(() => F().stops, 4000, 'panel'); await idle(); await wait(200); for (const [i, h] of [3, 1, 5, 2, 4].entries()) while (S().pipes[i] !== h) await tap('pipe' + i, 0, 200); await until(() => F().organ, 4000, 'organ'); ok(1, 'pipes match the window'); await idle(); },
  async tooEarly() { await view('coffin'); await use('peas', 'gus'); ok(S().inv.includes('peas') && !F().fed, 'shut tin, sleeping Gus: nothing'); },
  async cork() { await view('quibble'); await use('opener', 'quib'); await until(() => !G().busy && G().view === 'coffin' && F().awake, 20000, 'the big burp'); ok(F().cork, 'cork out, Gus awake'); },
  async peas() { await hold('peas'); if (S().inv.includes('peas')) D().querySelector('.slot[data-i="opener"]').click();   /* the opener may still be in hand */ await wait(500); ok(S().inv.includes('openpeas') && !S().inv.includes('opener'), 'opened the tin, opener used up'); D().getElementById('x').click(); await wait(200); await use('openpeas', 'gus'); await until(() => F().fed, 9000, 'fed'); ok(1, 'Gus is fed'); await idle(); },
  async short() { await view('bench'); const s = pt('bench', 'seat'); await press([s[0], s[1] - 100], .9); ok(!F().won, 'a short note does nothing'); await wait(300); await press([s[0], s[1] - 100], 4); ok(!F().won && !G().X.charge, 'holding too long blows it'); await wait(900); },
  async chord() { const s = pt('bench', 'seat'); const p = G().toCss(s[0], s[1] - 100); ev('pointerdown', ...p); await until(() => G().X.charge > .87, 6000, 'charge'); ev('pointerup', ...p); await until(() => F().won, 20000, 'the Slab crumbles'); await wait(900); },
};
