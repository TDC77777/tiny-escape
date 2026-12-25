// Room 2, start to finish, wrong moves included.
import { G, D, S, F, wait, ok, until, idle, tapAt, spot, mid, tap, hold, use, goto, home, drag, reload } from '../autoplay.js';
const TAPS = {2:1,3:0,6:2,7:3,8:1,9:1,10:2,11:1,12:1,14:2,15:3}, needle = () => Math.sin((G().T - (G().X.nt || 0)) * (1.9 + S().hits * .55));
async function view(v) { await goto(v); if (G().view !== v) throw new Error(`wanted ${v}, got ${G().view}`); }
export default {
  async wrongFirst() { await view('hamper'); await tap('gus'); ok(!F().gus, 'Gus stays stuck'); await view('pipes'); await tap('cover'); ok(!F().cover, 'cover stays on'); await view('cabinet'); await tap('dial0'); await tap('door'); ok(!F().cab, 'cabinet stays shut'); await view('door'); await tap('door'); await view('quibble'); await tap('quib'); await view('scales'); await tap('scales'); },
  async plunger() { await view('toilet'); await tap('face'); await tap('chain'); await tap('bowl'); await tap('plunger'); ok(S().inv.includes('plunger'), 'took plunger'); },
  async plunge() { for (let i = 0; i < 4; i++) await use('plunger', 'bowl'); await until(() => S().inv.includes('boot'), 6000, 'boot'); ok(1, 'the boot flies out'); },
  async roll() { await view('roll'); await tap('ear'); for (let i = 0; i < 5; i++) await tap('paper'); await drag([[540, 700], [540, 1000]]); ok(F().paper && S().inv.includes('ear'), 'whole roll pulled (the last bit by dragging), ear found'); await wait(700); },
  async bits() { await view('sink'); await tap('paw'); await view('quibble'); await tap('tail'); ok(['paw', 'tail', 'ear'].every(i => S().inv.includes(i)), 'all three bits found'); },
  async wrongBit() { await view('tub'); await use('paw', 'otter1'); ok(S().inv.includes('paw') && !F().fix1, 'wrong otter hands it back'); await tap('otter4'); },
  async otters() { await use('paw', 'otter0'); await use('ear', 'otter1'); await use('tail', 'otter2'); await until(() => S().inv.includes('duck'), 6000, 'duck'); ok(1, 'otters whole again, caught the duck'); },
  async weigh() { await view('scales'); for (const i of ['boot', 'duck', 'plunger']) { await use(i, 'scales'); await wait(300); } ok(F().weighed && S().inv.includes('boot'), 'weighed three things and kept them'); },
  async cabinet() { await view('cabinet'); while (S().dial[0] !== 8) await tap('dial0'); for (let i = 0; i < 2; i++) await tap('dial1'); for (let i = 0; i < 5; i++) await tap('dial2'); await until(() => F().cab, 4000, 'cabinet'); await idle(); await wait(200); await tap('soap'); await tap('fizz'); ok(S().inv.includes('soap') && S().inv.includes('fizz'), '8-2-5 opens it: soap and fizz'); },
  reload,
  async mixWrong() { await view('shower'); for (let i = 0; i < 4; i++) { await tap('curtain'); await wait(150); } await view('sink'); for (const i of [0, 0, 1, 2]) await tap('squirt' + i); await idle(); ok(!F().boost && !S().mix.length, 'wrong mixture is burped out'); await tap('squirt0'); await tap('glass'); ok(!S().mix.length, 'glass can be emptied'); },
  async mix() { for (const i of [1, 2, 1, 0]) await tap('squirt' + i); await until(() => S().inv.includes('booster'), 5000, 'booster'); ok(1, 'Bottom Booster made'); },
  async tug() { await view('hamper'); await use('soap', 'gus'); for (let i = 0; i < 3; i++) await tap('gus'); await until(() => S().inv.includes('valve'), 5000, 'valve'); ok(F().gus, 'Gus pops out, valve found'); },
  async stiff() { await view('horn'); await tap('gus'); await use('booster', 'gus'); ok(F().drunk, 'Gus is boosted'); await tap('gus'); ok(!S().hits, 'nothing counts while the pipes are open'); },
  async burp() { await view('quibble'); await use('fizz', 'quib'); await until(() => !G().busy && G().view === 'quibble', 30000, 'the big burp'); ok(F().cover, 'the burp blows the cover off'); },
  async pipes() { await view('pipes'); await tap('stub'); ok(!F().valve, 'pipes are stiff'); await use('valve', 'stub'); for (const i in TAPS) for (let k = 0; k < TAPS[i]; k++) await tap('p' + i); await until(() => F().pipes, 4000, 'pipes'); ok(1, 'pipes joined up'); await wait(400); },
  async miss() { await view('horn'); await until(() => needle() < -.3, 6000, 'needle low'); const c = mid(spot('gus')); await tapAt(...G().toCss(...c)); ok(S().hits === 0, 'too soon does not count'); },
  async hits() { for (let k = 0; k < 3; k++) { await idle(); await until(() => { const n = needle(); return n > .42 && n < .72; }, 9000, 'green'); await tapAt(...G().toCss(...mid(spot('gus')))); await wait(120); ok(S().hits === k + 1, `hit ${k + 1} in the green`); } },
  async blow() { await until(() => F().won, 16000, 'door blown'); await wait(900); },
};
