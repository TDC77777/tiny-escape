// Room 1, scene by scene: [saved game, place, what to set up]
const all = { book: 1, drawer: 1, chest: 1, blanket: 1, gotLog: 1, log: 1, fire: 1, gotIce: 1, melted: 1, cup: 1, jar: 1, fed: 1, gotToot: 1, fog: 1, star: 1, crank: 1, toads: 1, hand: 1, clock: 1, drawing: 1, brewed: 1 };
const got = { crank: 1, bellows: 1, halfA: 1, log: 1, ice: 1, key: 1, cauli: 1, hand: 1, feather: 1, halfB: 1 };
export default [
  [[{}, 'o0'], [{}, 'o1'], [{}, 'o2'], [{}, 'o3']],
  [[{ f: all, got, inv: ['bean', 'stinkcap', 'cheese', 'jar'] }, 'o0'], [{ f: all, got }, 'o1'], [{ f: all, got }, 'o2'], [{ f: all, got }, 'o3']],
  [[{}, 'shelf', g => { g.X.seq.push(3, 0, 4); }], [{ f: { drawer: 1 } }, 'shelf'], [{}, 'pegs'], [{ dial: [4, 3, 2] }, 'chest']],
  [[{ f: { chest: 1 } }, 'chest'], [{}, 'basket'], [{ f: { blanket: 1 } }, 'basket'], [{}, 'door', g => { g.X.doorFace = 'awake'; g.X.doorT = 1e9; }]],
  [[{}, 'window'], [{ f: { fog: 1 } }, 'window'], [{}, 'box', g => { g.X.done = ['01', '14', '47']; }], [{ f: { star: 1 } }, 'box']],
  [[{}, 'clock'], [{ f: { hand: 1, clock: 1 }, hands: [7, 2] }, 'clock'], [{}, 'kitchen'], [{ f: { cup: 1 }, got: { ice: 1 } }, 'kitchen']],
  [[{}, 'music'], [{ f: { crank: 1, toads: 1 } }, 'music', g => { g.X.lit = 4; g.X.litAt = 1e9; }], [{}, 'witch'], [{ f: { jar: 1, fire: 1 } }, 'witch', g => { g.X.giggle = 1e9; }]],
  [[{}, 'gusA'], [{ f: { fed: 1, fire: 1 } }, 'gusA'], [{ f: { fed: 1 } }, 'gusB'], [{ f: all, got, inv: ['jar'] }, 'fire']],
  [[{ f: { ...all, drunk: 1 } }, 'gusB', g => { g.X.dir = 3; g.X.strain = 1; }], [{ f: all }, 'gusB', g => { g.X.dir = 0; }], [{}, 'door', g => { g.X.doorFace = 'yuck'; g.X.doorT = 1e9; }], [{ f: { log: 1 }, pumps: 2 }, 'fire']],
  [2.3, 4.9, 8.2, 13].map(at => [{ f: { ...all, drunk: 1 }, got, secs: 1234, toots: 47 }, 'gusB', g => { setTimeout(() => { g.X.dir = 3; g.HS.find(h => h.id === 'finger').act(null); }, (24 - at) * 1000 - performance.now()); }]),   // the big finish: look 24 seconds after opening
];
