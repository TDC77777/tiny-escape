// Room 2: names, words, answers and hints.
export const CODE = [8, 2, 5];                         // boot, duck, plunger: the order printed on the toilet paper
export const WEIGHT = { boot: '8', duck: '2', plunger: '5', soap: '1', fizz: '3', paw: '0', ear: '0', tail: '1', valve: '4', booster: '3' };
export const MIX = ['ketchup', 'custard', 'swamp'], RECIPE = [1, 1, 2, 0];   // two custard, one swamp, one ketchup, in any order
export const ITEMS = {
  boot: ['Soggy boot', 'It has been down there since the plumbers went missing.'], plunger: ['Plunger', 'Every kingdom needs a sceptre.'], duck: ['Rubber duck', 'Squeak! Wearing a tiny witch’s hat.'],
  ear: ['Loose ear', 'It’s still listening. Whose is it?'], paw: ['Loose paw', 'It gave you a little wave.'], tail: ['Loose tail', 'Not a towel, then. It’s still wagging.'],
  soap: ['Slippery soap', 'Now 40% slipperier. You’ve already dropped it twice.'], fizz: ['Can of Swamp Fizz', 'Warning: contents extremely burpy.'], valve: ['Red valve wheel', 'It turns something. Something plumby.'], booster: ['Bottom Booster', 'It’s warm, it’s green, and it’s humming.'],
};
export const HINTS = f => [
  { done: f.gotPlunger, ready: 1, t: ['Something is stuck down the royal toilet.', 'There’s a tool for that standing right beside it.', 'Take the plunger from beside the toilet.'] },
  { done: f.boot, ready: f.gotPlunger, t: ['The toilet is blocked. You’re holding a plunger. Your moment has come.', 'Use the plunger on the toilet, and keep going. The lamps show how far you’ve got.', 'Pick the plunger, then tap the toilet bowl four times.'] },
  { done: f.paper, ready: 1, t: ['Somebody has printed something on the toilet paper.', 'It’s at the far end of the roll. Keep pulling!', 'Tap the toilet roll six times and look at the last sheet.'] },
  { done: f.duck, ready: 1, t: ['The otters in the bath have a duck. They can’t throw it, because some of their bits have come loose.', 'Look for a paw, an ear and a tail. Try the toothbrush mug, the spare toilet rolls and the towel rail.', 'Take the paw from the mug by the sink, the ear from the spare rolls and the tail from the towel rail. Then give each otter in the bath the bit it’s missing.'] },
  { done: f.weighed, ready: f.boot && f.duck, t: ['The cabinet has a pair of scales on it, and room for three numbers.', 'Weigh the three things printed on the toilet paper on the pink bathroom scales.', 'Put the boot, the duck and the plunger on the pink scales, one at a time, and remember the numbers.'] },
  { done: f.cab, ready: f.boot && f.duck, t: ['The toilet paper shows three things in a row. What do they weigh?', 'The code is the weight of the boot, then the duck, then the plunger.', 'Set the cabinet to 8, 2, 5.'] },
  { done: f.gus, ready: f.cab, t: ['Gus is wedged in the laundry basket. He needs to be a lot more slippery.', 'You found something slippery in the cabinet.', 'Use the soap on Gus, then tap him three times to pull him out.'] },
  { done: f.cover, ready: f.cab, t: ['Quibble hasn’t burped since 1893. Imagine if something helped.', 'There was a fizzy drink in the cabinet.', 'Give the Swamp Fizz to Quibble, the zombie quokka on the red stool. Hold on to something.'] },
  { done: f.valve, ready: f.cover && f.gus, t: ['The pipes behind the cover won’t turn. Something is missing.', 'Gus was sitting on it.', 'Use the red valve wheel on the pipes.'] },
  { done: f.pipes, ready: f.valve, t: ['The pipes should carry gas from the golden horn all the way up to the door.', 'Tap a square to turn it. The green glow shows how far the gas gets, so build it up from the bottom left corner.', 'Follow the glow from the bottom left: up, right, right, down, right, up, up, left, up, right, and out at the top right corner.'] },
  { done: f.boost || f.drunk, ready: 1, t: ['Someone behind the shower curtain is singing a recipe.', 'Listen to the whole song, then use the three squirty bottles by the sink. Custard is yellow, swamp water is blue and ketchup is red.', 'Squirt yellow twice, blue once and red once into the glass by the sink.'] },
  { done: f.drunk, ready: f.boost && f.gus, t: ['That drink is called Bottom Booster. Who do you know with a bottom that needs boosting?', 'Gus is standing by the golden horn, ready for work.', 'Give the Bottom Booster to Gus at the golden horn.'] },
  { done: f.won, ready: f.drunk && f.pipes, t: ['Gus is ready, and the pipes are ready. It’s all about timing.', 'Watch the needle on the big dial. Tap Gus when it’s in the green.', 'Tap Gus three times, each time while the needle points at the green part. If you miss, just try again.'] },
];
