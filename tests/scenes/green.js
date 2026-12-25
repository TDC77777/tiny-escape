// Room 4, scene by scene: [saved game, place, what to set up]
const all = { lock: 1, water: 1, bug: 1, maze: 1, placed: 1, moon: 1, dug: 1, burped: 1, vines: 1, bean: 1, food: 1, sown: 1, hot: 1 }, got = { snips: 1 }, mir = { 3: 1, 13: 0, 11: 0, 16: 1, 19: 0, 9: 1, 5: 0, 15: 0 };
export default [
  [[{}, 'o0'], [{}, 'o1'], [{}, 'o2'], [{}, 'o3']],
  [[{ f: all, got, inv: ['snips', 'mbean', 'mirror', 'trowel'] }, 'o0'], [{ f: all, got, inv: ['sock', 'chilli', 'grow'] }, 'o1'], [{ f: all, got }, 'o2'], [{ f: all, got }, 'o3']],
  [[{}, 'bench'], [{ jug: [4, 2] }, 'bench', g => { g.X.pick = 0; }], [{ f: { water: 1 } }, 'bench'], [{}, 'flowers']],
  [[{}, 'locker'], [{ f: { lock: 1 } }, 'locker'], [{ pats: 2 }, 'quibble'], [{ f: { bug: 1 } }, 'quibble']],
  [[{}, 'easel'], [{ f: { bug: 1 }, bug: 9 }, 'easel'], [{}, 'beam'], [{ f: { placed: 1, moon: 1 }, mir }, 'beam']],
  [[{}, 'guspot'], [{ digs: 3 }, 'guspot'], [{ f: { dug: 1 } }, 'guspot'], [{}, 'trap']],
  [[{}, 'trap', g => { setInterval(() => { g.X.open = 1; }, 10); }], [{}, 'door'], [{ vine: [3, 1] }, 'door'], [{ f: { vines: 1 }, vine: [] }, 'door']],
  [[{}, 'bed'], [{ f: { dug: 1, sown: 1 } }, 'bed'], [{ f: all }, 'bed', g => { setInterval(() => { g.X.grow = .55; g.X.puffT = g.T; }, 10); }], [{ f: { ...all, won: 1 } }, 'out']],
];
