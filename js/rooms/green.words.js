// Room 4: names, words, answers and hints.
export const FLOWERS = [['Red', '#e84a4a', 5], ['Yellow', '#ffc83a', 8], ['Blue', '#4aa3f0', 3], ['Purple', '#b45cf0', 6]];   // left to right on the shelf: name, colour, petals
export const ITEMS = {
  snips: ['Garden snips', 'Snip snap. Lovely noise.'], mbean: ['Magic bean', 'It’s trembling. It wants to be TALL.'], mirror: ['Hand mirror', 'You look wonderful. A bit green round the edges.'], trowel: ['Trowel', 'For digging things up. Or people.'],
  sock: ['Gus’s sock', 'It has been underground since spring. It’s still the freshest thing about him.'], chilli: ['Bum-Burner chilli', 'The label just says: “DON’T.”'], grow: ['Whoosh! plant food', 'One drop per year. Do NOT use the whole bottle.'],
};
export const HINTS = (f, S, vineOrder) => [
  { done: f.lock, ready: 1, t: ['The green locker has four numbers, and a coloured dot over each one.', 'Same colours as the flowers on the shelf. How many petals has each flower got?', `Red has 5 petals, yellow 8, blue 3 and purple 6. So the locker is ${S.dots.map(i => FLOWERS[i][2]).join(', ')}.`] },
  { done: f.water, ready: 1, t: ['The droopy plant wants exactly 4 pints. The jugs hold 5 and 3.', 'Fill the big jug and pour it into the small one. What’s left in the big one?', 'Fill the big one, pour into small, empty small, pour big into small, fill big again, pour big into small. Now big holds 4. Give it to the plant.'] },
  { done: f.bug, ready: 1, t: ['Quibble has swallowed something, and it’s tickling.', 'What do you do with a baby that needs to burp?', 'Tap Quibble’s tummy again and again, until all the lamps are lit.'] },
  { done: f.maze, ready: f.bug, t: ['The ladybird wants to get home, and home is across the big leaf.', 'Put your finger on her and drag her along the paths.', 'Drag the ladybird along the light paths to the flower. She can’t cross the dark lines.'] },
  { done: f.moon, ready: f.maze, t: ['The moonflower only opens in moonlight. The light comes in at the top left of the board.', 'One mirror is missing from the board. You were given one.', 'Put the mirror in the empty ring, then tap the mirrors to turn them until the beam reaches the bottom left corner.'] },
  { done: f.dug, ready: f.moon, t: ['Somebody has planted Gus.', 'The moonflower was holding something good for digging.', 'Use the trowel on Gus’s flowerpot, and keep digging.'] },
  { done: f.burped, ready: f.dug, t: ['The snapping plant is hungry. It likes things that smell.', 'What’s the smelliest thing you own?', 'Feed Gus’s sock to the snapping plant.'] },
  { done: f.vines, ready: f.lock, t: ['The door is behind all those vines, and you’ve got snips.', 'They only let go from the top. Cut the vine that lies over all the others first.', `Cut them in this order: ${vineOrder}.`] },
  { done: f.sown, ready: f.water && f.vines, t: ['The door’s no use. The sign says to leave by the roof! You’ll need something tall to climb.', 'You’ve got a magic bean and some very strong plant food. Where do beans go?', 'Put the magic bean in the flower bed, then pour the plant food on it.'] },
  { done: f.hot, ready: f.sown && f.burped && f.dug, t: ['The bean needs a warm wind to grow in. A very warm wind.', 'Gus is standing by the flower bed, and you’ve got something spicy.', 'Give the chilli to Gus at the flower bed.'] },
  { done: f.won, ready: f.hot && f.sown, t: ['Gus is ready to blow. Look how the bean likes it!', 'It shrinks when he stops, so don’t let him stop.', 'Tap Gus as fast as you can until the beanstalk goes through the roof.'] },
];
