# 04. Camera blockout in Three.js

![Guide frames from the blockout](../../../docs/images/blockout-camera-frames.jpg)

## Why

A video model invents the camera when you do not give it one, and it tends to start a shot still and settle at the end. Ten minutes of grey boxes decide the angles, lenses and moves for free, and give you still frames to pass as references.

## What to do

1. Open [the blockout template](../assets/blockout/blockout_template.html) in a browser. It is one HTML file: two grey mannequins, a floor grid, some buildings, foreground posts for parallax, and a `SHOTS` list you edit.
2. Write one entry per shot: start and end time, the act it belongs to, camera path points, what the camera looks at, focal length at start and end (mm), roll at start and end.
3. Press play. The panel shows, at every cut, the screen speed leaving one shot and entering the next, and the slowest moment inside any shot.
4. Fix until the gate passes, then press **Export guide frames**: it saves the middle frame of every shot as PNG, named by act and shot (`act1_a.png`, `act1_b.png`, `act1_c.png`). With three shots per act, that is three guides per act, one per beat. Ours for act 1 were taken at 0.6, 3.0 and 4.4 s.

How the template moves the camera: each shot runs along a Catmull-Rom path, timed by a Hermite curve whose entry and exit speeds are never zero. A short loop then scales those speeds so the screen speed at the end of each shot equals the start of the next. That is the same fix that turned our first blockout into the approved one.

## Lenses and moves that worked

| Move | Lens | Where we used it |
|---|---|---|
| camera glued upside down to the ceiling, fighter drops past the lens | 14 to 22 mm | act 1 opening |
| orbit with a continuous roll around a mid-air exchange | 18 to 28 mm | act 1 hits |
| skim low over the floor through debris, looking up | 16 to 32 mm | act 1 kick |
| spiral around two falling bodies, clouds close to the lens | 24 to 20 mm | act 2 |
| under them, straight up into the sun | 14 to 16 mm | act 2 |
| camera rolled 90 degrees, crash zoom on the clash | 16 to 50 mm | act 3 |
| rising aerial, rotating | 35 to 24 mm | act 3 shockwave |

Vertigo (dolly zoom) looked right in the blockout and wrong in the video: Kling bent the buildings. Keep it in the blockout only if the prompt will ask for a rigid multiplane instead (see [07 traps](07-traps.md)).

## How the frames enter the prompt (Route A)

Pass the three guide frames of the act as references 4, 5 and 6, after the two characters and the place, and add this line:

```text
Camera follows the grey blockout guides <<<image_4>>>, <<<image_5>>>, <<<image_6>>> in order:
copy only their camera angle, lens and framing; the grey mannequins are placeholders, never
draw them. The camera never settles, entering and leaving every shot in motion.
```

In Route B the guide frames can go in as `@image` references with the same sentence, or the camera can be written per numbered shot.

## What happened in VERA vs NINA

The first blockout was rejected: "a camera está tendo paradas... Nao pode comecar parado e terminar parado. Tem cenas que da para ter também parallax, efeito vertigo". The second one was approved. Measured on it:

- Entering divided by leaving speed at the 8 cuts: 1.00 to 1.02.
- Slowest moment in the film: 0.19 of the frame per second (the camera never stops).
- Parallax layers: gym rings, floor debris, clouds, antennas. Focal length animated in every shot, 14 to 55 mm.
- Both fighters inside the frame in 100 % of the frames of 6 of the 9 shots. In the other three, one of them leaves the frame for part of the shot (in shot 6 on purpose, for the whip pan).

No mannequin was ever drawn into a take.

## Gate

- The slowest moment inside any shot is above zero: the camera never stops.
- At every cut, entering speed divided by leaving speed is between 0.8 and 1.25.
- One guide frame per shot exported, named `act<N>_a.png`, `_b.png`, `_c.png`.
- Both fighters in frame wherever the shot is about both of them.
