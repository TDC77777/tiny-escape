// Room 2, scene by scene: [saved game, place, what to set up]
const all = { gotPlunger: 1, boot: 1, paper: 1, fix0: 1, fix1: 1, fix2: 1, duck: 1, weighed: 1, cab: 1, gus: 1, cover: 1, valve: 1, pipes: 1, boost: 1, drunk: 1 }, got = { plunger: 1, paw: 1, ear: 1, tail: 1, soap: 1, fizz: 1 };
export default [
  [[{}, 'o0'], [{}, 'o1'], [{}, 'o2'], [{}, 'o3']],
  [[{ f: all, got, inv: ['boot', 'duck', 'plunger', 'soap'] }, 'o0'], [{ f: all, got, inv: ['paw', 'ear', 'tail', 'fizz', 'valve', 'booster'] }, 'o1'], [{ f: all, got }, 'o2'], [{ f: all, got }, 'o3']],
  [[{}, 'toilet'], [{ f: { gotPlunger: 1 }, got, plunges: 2 }, 'toilet'], [{ pulls: 2 }, 'roll'], [{ f: { paper: 1 }, pulls: 6 }, 'roll']],
  [[{}, 'sink'], [{ mix: [1, 2], got }, 'sink'], [{}, 'tub'], [{ f: { fix0: 1, fix1: 1, fix2: 1 } }, 'tub']],
  [[{}, 'scales'], [{}, 'scales', g => { g.X.on = 'boot'; }], [{}, 'cabinet'], [{ f: { cab: 1 }, dial: [8, 2, 5] }, 'cabinet']],
  [[{}, 'hamper'], [{ f: { gus: 1 } }, 'hamper'], [{}, 'quibble'], [{ f: { cover: 1 }, got }, 'quibble']],
  [[{}, 'pipes'], [{ f: { cover: 1 } }, 'pipes'], [{ f: { cover: 1, valve: 1 } }, 'pipes'], [{}, 'shower']],
  [[{}, 'horn'], [{ f: { gus: 1 } }, 'horn'], [{ f: { ...all }, hits: 1 }, 'horn'], [{}, 'door']],
  [[{ f: { ...all, won: 1 } }, 'out'], [{ f: { ...all, won: 1 } }, 'out', g => { setInterval(() => { g.X.end && (g.X.end.quib = .6, g.X.end.gus = 1); }, 10); }]],
];
