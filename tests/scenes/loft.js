// Room 6, scene by scene: [saved game, place, what to set up]
const all = { trunk: 1, lens: 1, cup: 1, frame: 1, cog: 1, door: 1, lights: 1, packed: 1, awake: 1, hot: 1 }, got = { lens: 1, megaphone: 1, cog: 1, sprouts: 1 };
export default [
  [[{}, 'o0'], [{}, 'o1'], [{}, 'o2'], [{}, 'o3']],
  [[{ f: all, got, inv: ['lens', 'megaphone', 'cog', 'sprouts'] }, 'o0'], [{ f: all, got }, 'o1'], [{ f: all, got }, 'o2'], [{ f: all, got }, 'o3']],
  [[{}, 'tree'], [{ f: { lights: 1 } }, 'tree'], [{}, 'trunk'], [{ f: { trunk: 1 } }, 'trunk']],
  [[{}, 'scope'], [{ f: { lens: 1 }, star: [2350, 560] }, 'scope', g => { g.X.sx = 2350; g.X.sy = 560; }], [{ f: { lens: 1 } }, 'scope', g => { g.X.sx = 1500; g.X.sy = 1700; }], [{ press: [1, 2] }, 'cup']],
  [[{ f: { cup: 1 } }, 'cup'], [{}, 'portrait'], [{ tile: [0, 0, 0, 0, 0, 0, 0, 0, 1] }, 'portrait'], [{ f: { frame: 1 } }, 'portrait']],
  [[{}, 'gears'], [{ f: { cog: 1 }, gear: [2, 0, 4, 3, 1], peg: [2, 0, null, 3, null] }, 'gears'], [{ f: { cog: 1, door: 1 }, gear: [2, 0, 4, 3, 1], peg: [2, 0, 4, 3, 1] }, 'gears'], [{}, 'door']],
  [[{ f: { door: 1 } }, 'door'], [{ side: [0, 1, 2, 1, 1, 1] }, 'balance'], [{}, 'balance'], [{}, 'quibble']],
  [[{}, 'quibble', g => { g.X.q = 'burp'; }], [{}, 'hammock'], [{ f: { awake: 1 } }, 'hammock'], [{}, 'sleigh']],
  [[{ f: all }, 'sleigh'], [{ del: 2 }, 'flight', g => { g.X.fl.t = 5; g.X.fl.x = 900; }], [{ f: { ...all, won: 1 } }, 'out'], [{ f: { ...all, won: 1 } }, 'out', g => { g.X.end = { t: 0, gus: 1, quib: .5 }; }]],
];
