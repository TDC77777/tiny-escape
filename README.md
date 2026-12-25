# Toot & Trouble

A tiny one-room escape game for the phone. You are a witch's new apprentice, the witch is asleep, her zombie is hungry, and the enchanted Door won't open for anything less than the worst smell in history.

**Play:** https://tdc77777.github.io/tiny-escape/

On an iPhone, open the link in Safari, tap Share, then **Add to Home Screen**. After the first load it plays offline. It also works with a mouse in any desktop browser.

## How it is made

- Plain HTML, CSS and JavaScript modules. No build step, no libraries, no trackers, no servers.
- `js/theme.js` holds every name, line, hint and puzzle answer. `js/game.js` is the game, `js/stage.js` draws, `js/audio.js` synthesises every sound (yes, all of them).
- The pictures are rendered from code. `art/scene.py` models the whole hut in Blender's Python module, `art/bake.py` renders it, `art/pack.py` writes `art/*.webp` and `js/scenes.js`.
- `sw.js` keeps the game offline. It is generated: run `node tools/stamp.mjs` after any change so phones pick up the new version.

## Run and check it

```
python3 -m http.server 8000      # then open http://localhost:8000/
node tools/stamp.mjs --check     # is sw.js up to date?
```

`http://localhost:8000/tests/` plays the whole game by itself in a phone-sized frame, wrong moves and a mid-game reload included, and says PASSED or FAILED. Add `?w=1400&h=900` for a desktop window or `?stop=brew` to stop after a step.

To change the art you need Python with `bpy`, `pillow` and `numpy`: `cd art && sh run.sh /tmp/raw && python pack.py /tmp/raw`, then stamp.

<details><summary>Spoilers: the way out</summary>

1. The stripy sock gives the order for the potion bottles. Inside the drawer: a crank.
2. Count bats, pumpkins and candles (4, 3, 5) for the chest: bellows and half a drawing.
3. Log from the basket, bellows, and the fire is lit. Melt the ice, take the key, open the cupboard: cauliflower and the clock's long hand.
4. Feather from the hat, tickle the witch, take her jar.
5. Cauliflower to Gus. Catch the result in the jar. Let it out at the window to see the star shape, draw it on the purple box: moonbean.
6. Crank on the music box, repeat the tune on the toads: stinkcap.
7. The other half of the drawing is where Gus was sitting. It shows ten past seven. Set the clock: cheese.
8. All three in the cauldron, stir, fill the jar, give it to Gus, turn his back to the Door, pull his finger.

</details>
