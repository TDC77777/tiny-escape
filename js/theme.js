// Names, words, answers. Change the story here without touching the engine.
export const TITLE = 'Toot & Trouble';
export const ANSWERS = {
  chest: [4, 3, 5],                         // bats, pumpkins, candles in the room
  bottles: [3, 0, 4, 6, 2],                 // drop, heart, star, moon, bolt: top to bottom on the sock
  tune: [0, 0, 4, 4, 5, 5, 4],              // Twinkle Twinkle Little Star (traditional)
  stars: ['01', '14', '47', '78', '58', '45'], // edges drawn on the window, as pairs of studs
  clock: [7, 2],                            // short hand, long hand (as numbers on the face): ten past seven
};
export const ITEMS = {
  bellows: ['Bellows', 'Squeeze them and they blow air. They also sound very rude.'], log: ['Log', 'Dry and ready to burn.'],
  crank: ['Little crank', 'A handle that has lost whatever it used to turn.'], ice: ['Block of ice', 'There is a key frozen in the middle! Something hot would help.'],
  key: ['Brass key', 'Still a bit chilly.'], feather: ['Feather', 'Extremely tickly.'], cauli: ['Cauliflower', 'If you squint, it looks a lot like a brain.'],
  hand: ['Long clock hand', 'The long one. It shows the minutes.'], jar: ['Empty jar', 'You could catch something in here.'], toot: ['Bottled toot', 'A fresh, warm zombie toot. It is steaming up the glass.'],
  potion: ['Grand Toot Potion', 'It rumbles when you hold it. Only a zombie tummy could take this.'], bean: ['Moonbean', 'The more you eat, the more you… you know.'],
  stinkcap: ['Stinkcap', 'A mushroom that smells of old socks.'], cheese: ['Boggy cheese', 'The mouse would not even touch it.'],
  halfA: ['Torn drawing', 'Half of a crayon drawing. The other half must be somewhere.'], halfB: ['Torn drawing', 'Half of a crayon drawing. The other half must be somewhere.'],
  drawing: ['Crayon drawing', 'Somebody drew the big clock. Look at where the hands point!'],
};
export const DOOR = [
  'I am the Door. Nobody leaves until I smell something truly TERRIBLE.', 'Three hundred years of stinks have gone up this nose. Not one ever knocked me over.',
  'Only the legendary GRAND TOOT could flatten me. And nobody has the recipe. Except in that book over there. Oh, bother.', 'Zzz… mmf… is that lavender? Pathetic.'];
export const GUS_HUNGRY = ['“Braaaaaains…”', '“Gus… so… hungryyy…”', '“Braaains? Pleeease?”'];
export const GUS_FED = ['“Urrrp. Good brain.”', '“Gus… bit… gassy.”', '“Pull… Gus’s… finger.”'];
export const WITCH = ['Madam Mildew is fast asleep. Every snore comes with a tiny toot.', 'She is hugging an empty jar. It won’t budge. She must be ticklish, though. Everyone is ticklish.'];

// Hints, in the order that makes sense. ready(): can it be done now? done(): already done?
export const HINTS = f => [
  { done: f.drawer, ready: 1, t: ['Two things in this hut have the same little shapes on them.', 'The stripy sock on the wall and the potion bottles on the shelf.', 'Tap the bottles in the sock’s order, from top to bottom: drop, heart, star, moon, lightning.'] },
  { done: f.chest, ready: 1, t: ['The green chest has pictures on it. They want you to count something.', 'Spin the room and count every bat, pumpkin and candle. There is a bat on every wall!', 'Set the chest to 4 bats, 3 pumpkins and 5 candles.'] },
  { done: f.gotLog, ready: 1, t: ['A fire needs something to burn.', 'Peek under the pink blanket in the basket by the door.', 'Tap the blanket, then take the log.'] },
  { done: f.fire, ready: f.chest && f.gotLog, t: ['The cauldron is cold, but there are still a few red embers under it.', 'Put the log under the cauldron, then give the embers some air.', 'Use the log on the fireplace. Then pick the bellows and tap the fire three times.'] },
  { done: f.gotIce, ready: 1, t: ['There is something shiny in the kitchen bucket.', 'Take the block of ice. There’s a key inside it.', 'Tap the ice in the bucket on the kitchen counter.'] },
  { done: f.melted, ready: f.fire && f.gotIce, t: ['You have something frozen, and now you have something hot.', 'Put the ice by the fire.', 'Pick the ice, then tap the fire. Take the key when it has melted.'] },
  { done: f.cup, ready: f.melted, t: ['That little key must open something.', 'Look for a keyhole in the kitchen.', 'Use the key on the blue cupboard above the counter.'] },
  { done: f.jar, ready: 1, t: ['The sleeping witch is holding a jar you’ll need.', 'She won’t let go… unless she gets the giggles.', 'Take the feather from the hat on the wall, then use it on the witch’s nose.'] },
  { done: f.fed, ready: f.cup, t: ['Gus the zombie is hungry for brains. Do you have anything brain-shaped?', 'He isn’t very good at telling brains from vegetables.', 'Give the cauliflower to Gus.'] },
  { done: f.gotToot || f.fog, ready: f.fed && f.jar, t: ['Cauliflower makes zombies very gassy. That could be useful.', 'You could catch a toot in something and keep it.', 'Pick the empty jar and tap Gus.'] },
  { done: f.fog, ready: f.gotToot, t: ['Someone drew on the window with a finger. You’d see it if the glass were steamed up.', 'What’s warm and steamy and in a jar?', 'Use the bottled toot on the window.'] },
  { done: f.star, ready: f.fog, t: ['The drawing on the window has dots. So does something right below it.', 'Copy the window’s shape onto the purple box, stud to stud.', 'Start at the top left stud. Go right, down, down, right, up, then left to the middle.'] },
  { done: f.crank, ready: f.drawer, t: ['The little crank fits something with a hole in its side.', 'Look above the six toads.', 'Use the crank on the pink music box.'] },
  { done: f.toads, ready: f.crank, t: ['The music box has six coloured lights. There are six coloured toads.', 'Watch the lights and tap the toads in the same order. It’s a tune you know!', 'Red, red, blue, blue, purple, purple, blue.'] },
  { done: f.drawing, ready: f.chest && f.fed, t: ['You’ve seen half a drawing. Where’s the other half?', 'One half was in the chest. Gus was sitting on the other one.', 'Take both halves, pick one, then tap the other to join them.'] },
  { done: f.hand, ready: f.cup, t: ['The tall clock is missing something.', 'It needs its long hand. You found one in the kitchen cupboard.', 'Use the long clock hand on the clock.'] },
  { done: f.clock, ready: f.hand && f.drawing, t: ['What time is it in the crayon drawing?', 'Drag the clock’s hands until they match the drawing.', 'Short hand to the 7, long hand to the 2.'] },
  { done: f.brewed, ready: f.star && f.toads && f.clock && f.fire, t: ['You have everything in the recipe book.', 'Drop all three ingredients into the cauldron, then stir.', 'Use the moonbean, the stinkcap and the cheese on the cauldron. Then tap it three times to stir.'] },
  { done: f.potion || f.drunk, ready: f.brewed && (f.fog), t: ['The potion is ready. What could you carry it in?', 'The jar is empty again!', 'Use the empty jar on the cauldron.'] },
  { done: f.drunk, ready: f.potion, t: ['The recipe says who should drink it. Not you!', 'It’s Gus’s big moment.', 'Give the potion to Gus.'] },
  { done: f.won, ready: f.drunk, t: ['Gus is loaded. Think carefully about which way he’s pointing.', 'His bottom should face the Door. Then do what everyone does with a gassy friend.', 'Tap Gus until his back is to the Door, then pull his finger.'] },
];
