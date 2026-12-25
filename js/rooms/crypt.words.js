// Room 3: names, words, answers and hints.
export const HEIGHTS = [3, 1, 5, 2, 4];               // organ pipes, left to right: the ghosts in the window
export const ORDER = [3, 1, 4, 0, 2];                 // plaques, oldest first (places in PLAQUES)
export const PLAQUES = [                               // top row left to right, then bottom row
  ['AUNT PHEW', ['I arrived', 'just after', 'the Dame.', 'Worse luck.']], ['SIR TOOTSALOT', ['I came right', 'after Pong.', 'Couldn’t smell', 'a thing.']], ['COUNT BELCHULA', ['The new boy.', 'I’m still', 'settling in.']],
  ['OLD PONG', ['I was here', 'FIRST.']], ['DAME WINDIFRED', ['I came right', 'after the', 'knight.']]];
export const SLAB = ['“I am the Slab. I have stood here for six hundred years. My foot has gone to sleep.”', '“Only one thing has ever moved me: the Lost Chord. The LOWEST note of all.”', '“Nobody can play it. You’d need a very big organ. And a very windy organist.”'];
export const ITEMS = {
  net: ['Ghost net', 'For catching anything that won’t keep still.'], teeth: ['Chattering teeth', 'Somebody will be missing these. Mind your fingers.'], opener: ['Swamp Army Knife', 'Opens tins. Pulls corks. Scares pigeons.'], peas: ['Tin of mushy peas', 'Rest in peas. There’s no ring on the lid.'],
  openpeas: ['Open tin of peas', 'Warm, green, mushy and extremely gassy.'], bone: ['Loose arm', 'The otters used it for stirring.'], okey: ['Fancy brass key', 'It has a musical sort of jingle.'],
};
/** Which candles to tap from here to get all five lit (each tap flips its neighbours too). */
export function candleTaps(lit) { let best = null; for (let m = 0; m < 32; m++) { const l = lit.map(Boolean); for (let i = 0; i < 5; i++) if (m >> i & 1) for (const k of [i - 1, i, i + 1]) if (k >= 0 && k < 5) l[k] = !l[k]; if (l.every(Boolean)) { const L = [0, 1, 2, 3, 4].filter(i => m >> i & 1); if (!best || L.length < best.length) best = L; } } return best || []; }
const nth = ['first', 'second', 'third', 'fourth', 'fifth'], list = L => L.map(i => nth[i]).join(', ').replace(/, ([^,]*)$/, ' and $1');
export const HINTS = (f, S) => [
  { done: f.candles, ready: 1, t: ['There are five candles on the altar. They want to be lit together.', 'Tapping a candle flips the ones next to it as well. Work from one end.', `Tap the ${list(candleTaps(S.lit))} candle, counting from the left.`] },
  { done: f.plaques, ready: 1, t: ['Five people are buried here, and they’re very proud of who came first.', 'Read all five stones by the door. Tap them in order, oldest first.', 'Old Pong, Sir Tootsalot, Dame Windifred, Aunt Phew, Count Belchula.'] },
  { done: f.gotTeeth, ready: f.candles, t: ['Something is snapping about on the skull rug.', 'It bites, so don’t use your hands. There was a net in the altar.', 'Pick the net, go to the rug, and tap the teeth when they land.'] },
  { done: f.mildew, ready: f.gotTeeth, t: ['Whose teeth are those? Who’s been looking for something in a very silly place?', 'A pair of stripy legs is sticking out of the big urn.', 'Give the teeth to the legs in the urn.'] },
  { done: f.bone, ready: 1, t: ['The otters are playing a game with three pots.', 'Tap a pot to start. Keep your eyes on the one with the otter in it.', 'Find the otter three times. It doesn’t matter if you miss, you keep the ones you’ve won.'] },
  { done: f.arm, ready: f.bone, t: ['You have a spare arm. Who’s short of one?', 'He’s thin, he’s polite, and he’s standing left of the organ.', 'Give the arm to the skeleton.'] },
  { done: f.stops, ready: f.arm, t: ['The skeleton gave you a musical sort of key.', 'There’s a brass keyhole on the front of the organ.', 'Use the key on the organ.'] },
  { done: f.organ, ready: f.stops, t: ['The five big pipes slide up and down. Each has a coloured ring.', 'Look at the ghosts in the stained glass window. Same colours, different heights.', 'From the left: red 3, orange 1, green 5, blue 2, purple 4. The marks beside each pipe show its height.'] },
  { done: f.awake, ready: f.mildew, t: ['Gus is fast asleep in his coffin. It would take something VERY loud.', 'Somebody next to the organ is about to explode. What’s stopping him?', 'Use the Swamp Army Knife to pull the cork out of Quibble.'] },
  { done: f.fed, ready: f.awake && f.plaques && f.mildew, t: ['Gus is awake, and he wants breakfast.', 'You have a tin of peas, and something that opens tins.', 'Put the tin and the Swamp Army Knife together. Then give the open peas to Gus.'] },
  { done: f.won, ready: f.fed && f.organ, t: ['Gus is at the organ, full of peas. The Slab is waiting for the lowest note of all.', 'Press and HOLD Gus. The pipes light up one by one.', 'Hold Gus until all five pipes are lit, then let go at once.'] },
];
