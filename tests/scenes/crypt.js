// Room 3, scene by scene: [saved game, place, what to set up]
const all = { candles: 1, plaques: 1, gotTeeth: 1, mildew: 1, bone: 1, arm: 1, stops: 1, organ: 1, cork: 1, awake: 1, peasOpen: 1, fed: 1 }, got = { net: 1, peas: 1 }, pipes = [3, 1, 5, 2, 4], lit = [1, 1, 1, 1, 1];
export default [
  [[{}, 'o0'], [{}, 'o1'], [{}, 'o2'], [{}, 'o3']],
  [[{ f: all, got, pipes, lit, inv: ['net', 'teeth', 'opener', 'peas'] }, 'o0'], [{ f: all, got, pipes, lit }, 'o1'], [{ f: all, got, lit }, 'o2'], [{ f: all, got, lit }, 'o3']],
  [[{}, 'altar'], [{ f: { candles: 1 }, lit }, 'altar'], [{ order: [3, 1] }, 'plaques'], [{ f: { plaques: 1 } }, 'plaques']],
  [[{}, 'tomb'], [{ cups: 2 }, 'tomb', g => { g.X.up = 1; }], [{}, 'rug'], [{}, 'urn']],
  [[{}, 'urn', g => { setTimeout(() => { g.X.pop = g.T; setInterval(() => { g.X.pop = g.T - .45; }, 10); }, 500); }], [{}, 'tony'], [{ f: { arm: 1 } }, 'tony'], [{}, 'organ']],
  [[{ f: { stops: 1 } }, 'organ'], [{ f: { stops: 1, organ: 1 }, pipes }, 'organ'], [{}, 'window'], [{}, 'quibble']],
  [[{ f: { cork: 1 } }, 'quibble'], [{}, 'quibble', g => { g.X.q = 'burp'; }], [{}, 'coffin'], [{ f: { awake: 1 } }, 'coffin']],
  [[{ f: { awake: 1 } }, 'coffin', g => { g.X.eat = 1; }], [{ f: { fed: 1 } }, 'coffin'], [{}, 'bench'], [{ f: { fed: 1, stops: 1, organ: 1 } }, 'bench']],
  [[{ f: { fed: 1, stops: 1, organ: 1 } }, 'bench', g => { setInterval(() => { g.X.charge = .6; g.cam.shake = 0; }, 10); }], [{}, 'door'], [{}, 'door', g => { g.X.sweat = 1; }], [{ f: { ...all, won: 1 } }, 'out']],
];
