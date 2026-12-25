// Room 5, scene by scene: [saved game, place, what to set up]
const all = { fz: 1, meat: 1, burger: 1, served: 1, coin: 1, juke: 1, till: 1, shake: 1, freeze: 1, beansIn: 1, pepIn: 1, pot: 1, bowl: 1, hot: 1 }, got = { patty: 1, ladle: 1 }, pep = ['fz', 'till', 'booth', 'oven', 'quib'], o = ['patty', 'cheese', 'tomato', 'lettuce', 'eyeball'];
export default [
  [[{}, 'o0'], [{}, 'o1'], [{}, 'o2'], [{}, 'o3']],
  [[{ f: all, got, pep, inv: ['patty', 'burger', 'coin', 'pepper'] }, 'o0'], [{ f: all, got, pep, inv: ['beans', 'ladle', 'shake', 'bowl'] }, 'o1'], [{ f: all, got, pep }, 'o2'], [{ f: all, got, pep }, 'o3']],
  [[{}, 'neon'], [{}, 'freezer'], [{ f: { fz: 1 } }, 'freezer'], [{}, 'grill']],
  [[{ f: { meat: 1 }, stack: o }, 'grill'], [{}, 'booth'], [{ f: { served: 1 } }, 'booth', g => { g.X.eat = 1; }], [{}, 'juke']],
  [[{ f: { coin: 1 }, found: [0, 1, 2, 3, 4, 5, 6] }, 'juke'], [{ typed: '2' }, 'till'], [{ f: { till: 1 } }, 'till'], [{}, 'shakes', g => { g.X.pick = 1; }]],
  [[{}, 'stove'], [{ f: { beansIn: 1 } }, 'stove'], [{ f: { beansIn: 1, pepIn: 1, pot: 1 } }, 'stove', g => { g.X.ladle = 1; g.X.st = 15; }], [{}, 'quibble']],
  [[{ f: { freeze: 1 } }, 'quibble'], [{}, 'lane'], [{ f: { hot: 1 }, pins: [0, 1] }, 'lane'], [{ f: { hot: 1 } }, 'lane', g => { g.X.pull = [-120, 260]; }]],
  [[{ f: { hot: 1 } }, 'lane', g => { g.X.ball = { u: .4, v: .9, r: 1, a: 0, s: 0 }; }], [{ f: { ...all, won: 1 } }, 'out']],
];
