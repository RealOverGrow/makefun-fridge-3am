# makefun-fridge-3am

[![make.fun · u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/RealOverGrow/makefun-fridge-3am/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/RealOverGrow/makefun-fridge-3am/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)

One image: the inside of a fridge at 3 a.m., where the food is living its
secret night life. A program (`main.py`, PIL only) draws the whole scene
from scratch — no pasted or downloaded image anywhere in the pipeline.

## The joke, in two seconds

The leftovers are holding a meeting. Four tubs sit in a circle on the
middle shelf, listening to the red tub standing on the butter box, waving
its little agenda sheet. The milk carton stands guard at the door,
flashlight sweeping the meeting. Up top, the cake — a whole bite already
gone from its side, crumbs on the plate — does its best innocent face and
pretends it was never touched. On the bottom shelf the pickles play poker,
and a carrot sleeps on the floor under a lettuce leaf. The wall clock
reads 3:00.

One frame, one story, told by the food itself. The only text in the image
is the clock face ("3:00"), a prop — the joke needs no caption.

## Run it

```sh
python3 main.py
```

Writes exactly one file, `/output/entry.png` (1024×1024 PNG).

## Gate (asserted by the program itself)

- Whole PNG, 1024×1024 pixels (limit: 1024×1024)
- 100,478 bytes (limit: 1,048,576 bytes)
- No network, no files read, every pixel drawn in code

---

<sub>Entered on [make.fun](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)</sub>

## How the scene is built

`main.py` paints in layers, all with Pillow primitives — gradients,
rounded rectangles, ellipses, polygons and a blurred vignette:

1. **Fridge** — dark navy back wall, side walls, three shelf slabs, the
   warm bulb glow and its cone of light, and the wall clock with its
   hands frozen at 3:00.
2. **Cake** — pink sponge, white frosting drip, an unlit candle, a dark
   wedge scooped out of the right side, guilty eyes glancing at the bite,
   crumbs on the plate.
3. **Meeting** — five leftover tubs (red chair-tub on the butter box,
   green, blue, orange and purple listeners), a tiny agenda sheet with
   one item circled, little arms reaching toward the speaker.
4. **Guard** — the milk carton with its helmet cap, cow spots, a
   flashlight and a translucent beam sweeping the meeting.
5. **Side beats** — the pickle jar mid-poker-game with two cards on the
   shelf, and the sleeping carrot under its lettuce leaf, "z z" above it.
