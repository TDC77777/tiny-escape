// Room 6: names, words, answers and hints.
export const ITEMS = {
  lens: ['Telescope lens', 'Everything looks bigger. Even Gus’s nose hair.'], megaphone: ['Megaphone', 'Makes loud things LOUDER. Please be careful.'], cog: ['Golden cog', 'Round, shiny, and nine teeth. More than Gus has.'], sprouts: ['Three-day-old sprouts', 'The most powerful vegetable known to bottoms.'],
};
export const HINTS = (f, S, X_) => [
  { done: f.trunk, ready: 1, t: ['Four bats are holding up numbers for the purple trunk.', 'Bats hang upside down, so THEY can read the numbers the right way up. Can you?', `Turn your phone (or your head) upside down and read along the row: ${S.code.join(', ')}.`] },
  { done: f.lens, ready: f.trunk, t: ['The telescope by the round window is all blurry.', 'Something round and shiny was in the trunk.', 'Use the lens on the telescope.'] },
  { done: f.cup, ready: f.lens, t: ['The green cupboard wants five arrows in the right order.', 'Somebody out there in the night sky is waving a banner.', `Drag the sky around in the telescope until you find the otter’s balloon. The arrows are ${S.arrows.map(a => ['up', 'right', 'down', 'left'][a]).join(', ')}.`] },
  { done: f.frame, ready: 1, t: ['The portrait in the gold frame has been put together all wrong.', 'Every piece turns when you tap it.', 'Tap the pieces until they make one picture. There’s something behind it.'] },
  { done: f.door, ready: f.frame, t: ['The big doors are chained up. The chain goes to a machine full of gears.', 'Fit the golden cog in with the others, then choose a peg for each. They should just touch, with no gaps and no overlaps.', `From left to right: ${X_.gears}. Then tap the handle.`] },
  { done: f.lights, ready: 1, t: ['The otters are all tied up in fairy lights.', 'Drag the big bulbs apart until no wires cross. Crossed wires glow red.', 'Try to make a ring: put bulbs that are joined up next to each other round the outside.'] },
  { done: f.packed, ready: 1, t: ['The presents have to be packed so the sleigh doesn’t tip.', 'Both sides of the scales need the same total, and all six presents have to be on.', `Each side has to add up to ${S.w.reduce((a, b) => a + b) / 2}. One way: put ${X_.side} on the left and the rest on the right.`] },
  { done: f.awake, ready: f.cup, t: ['Madam Mildew is asleep, and she’s the only one who knows where the sprouts are.', 'You need a very, very loud noise. Who do you know?', 'Give the megaphone to Quibble.'] },
  { done: f.hot, ready: f.awake, t: ['Every sleigh needs an engine.', 'Yours is standing behind it in a red hat, and he’s always hungry.', 'Give the sprouts to Gus behind the sleigh.'] },
  { done: f.won, ready: f.hot && f.door && f.lights && f.packed, t: ['Doors open, otters ready, presents packed, engine rumbling.', 'Go to the sleigh and tap Gus for lift-off.', 'Up in the sky, tap to drop a present just before each chimney. Six will do it, and you can’t run out.'] },
];
