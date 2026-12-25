# Toot & Trouble

Six tiny escape rooms for the phone. You are a witch's new apprentice. There is a zombie who eats anything, a quokka who can burp a ship off course, some otters who keep losing bits, and a lot of wind. Each room is its own escape with its own clock, so you can race.

**Play:** https://tdc77777.github.io/tiny-escape/

On an iPhone, open the link in Safari, tap Share, then **Add to Home Screen**. After the first load it plays offline. It also works with a mouse in any desktop browser.

## How it is made

- Plain HTML, CSS and JavaScript modules. No build step, no libraries, no trackers, no servers.
- `js/engine.js` runs any room: saving, carrying, turning the room, hints, the clock and the win card. `js/stage.js` draws, `js/audio.js` synthesises every sound (yes, all of them), `js/outside.js` is the start screen and the list of rooms.
- Each room is one file in `js/rooms/`, listed in `js/rooms/index.js`, with its names, lines and hints beside it in `<room>.words.js` (the first room's are in `js/theme.js`). `js/rooms/kit.js` holds what they share.
- The pictures are rendered from code with Blender's Python module: `art/scene.py` is the first room, `art/room_<room>.py` the others, `art/cast.py` the characters. `art/pack.py` writes the `.webp` pictures and the `*.scenes.js` files that say where everything is.
- `sw.js` keeps the game offline. It is generated: run `node tools/stamp.mjs` after any change so phones pick up the new version. Phones only download the files that changed.

## Run and check it

```
python3 -m http.server 8000      # then open http://localhost:8000/
node tools/stamp.mjs --check     # is sw.js up to date?
```

`http://localhost:8000/tests/?room=<room>` plays that room by itself in a phone-sized frame, wrong moves and a mid-game reload included, and says PASSED or FAILED. The rooms are `hut`, `loo`, `crypt`, `green`, `diner` and `loft`. Add `&w=1500&h=850` for a desktop window, or `&stop=<step>` to stop after a step. `tests/gallery.html?room=<room>&set=1` shows the room scene by scene, four at a time.

To change the art you need Python with `bpy`, `pillow` and `numpy`: `cd art && sh run.sh /tmp/raw crypt && python pack.py /tmp/raw crypt`, then stamp. Leave the room out for the first one.

<details><summary>Spoilers: the way out of the first room</summary>

1. The stripy sock gives the order for the potion bottles. Inside the drawer: a crank.
2. Count bats, pumpkins and candles (4, 3, 5) for the chest: bellows and half a drawing.
3. Log from the basket, bellows, and the fire is lit. Melt the ice, take the key, open the cupboard: cauliflower and the clock's long hand.
4. Feather from the hat, tickle the witch, take her jar.
5. Cauliflower to Gus. Catch the result in the jar. Let it out at the window to see the star shape, draw it on the purple box: moonbean.
6. Crank on the music box, repeat the tune on the toads: stinkcap.
7. The other half of the drawing is where Gus was sitting. It shows ten past seven. Set the clock: cheese.
8. All three in the cauldron, stir, fill the jar, give it to Gus, turn his back to the Door, pull his finger.

</details>

The other rooms' answers change from game to game in places. The Hint button in each room gives them, in three steps.
