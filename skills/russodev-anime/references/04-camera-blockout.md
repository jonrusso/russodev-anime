# 04. Camera references and blockout in Three.js

![Guide frames from the blockout](../../../docs/images/blockout-camera-frames.jpg)

## Why

A video model invents the camera when you do not give it one, and it tends to start a shot still and settle at the end. Ten minutes of grey boxes decide the angles, lenses and moves for free, and give you still frames to pass as references.

## Before the blockout: impact references with more than three vanishing points

The director's words: "usamos também o pinterest para referencia, onde encontramos esses desenhos com mais de 3 pontos de fuga para ter cenas mais impactantes". Before any camera was blocked, we searched Pinterest for anime fight drawings built on four or five vanishing points and used them to guide the camera and the composition of the impact shots. One of the pins we used: [a perspective study from a fight anime](https://ie.pinterest.com/pin/617837642700816730/).

Why it works: one or two vanishing points read as a calm, level camera. With three, the verticals converge too and the angle becomes steep. With four or five (curvilinear, fisheye), every straight line bends toward the edges of the frame and the hit seems to burst out of the screen.

1. **Search.** Try terms such as "anime perspective", "five point perspective anime", "fisheye anime fight" and "dynamic perspective drawing". Keep only the frames where you can count more than three vanishing points.
2. **Read each one into numbers.** For each impact beat, write where the vanishing points are, where the horizon sits, how close the camera is, how wide the lens is and which body part comes at the lens.
3. **Block it.** The Three.js camera is a normal lens, so it can show three vanishing points at most. Take it as far as it goes (14 to 22 mm, very close, a steep angle, a little roll) and write the curvature into the prompt in words.
4. **Keep it a link.** Third-party drawings are a guide for whoever plans the camera. Do not upload them to the generation, and do not put them in your repository: keep the link and a line about what you took from them, the same as for the style references.

### Perspective: horizon, camera height, lens

The vanishing points come from three choices. Write all three down for every shot.

| Choice | What it does | How to set it in the blockout |
|---|---|---|
| **Horizon** | the line at the camera's height; every level line meets on it. Low in the frame: the fighter towers over the city. High in the frame: the floor fills the shot and the fighter looks small | the template draws it as a blue line; tilt it with `roll` for a Dutch angle |
| **Camera height** | low camera looking up (worm's eye): power, the hit coming down on us. High camera looking down (bird's eye): the fall, the city, the scale of the damage. Eye level: the face-off and the line of dialogue | the `y` of the `path` points against the fighters' height (about 1.7) |
| **Lens** | wide (14 to 24 mm): the fist close to the lens grows huge and the lines spread fast toward the vanishing points. Long (35 to 55 mm): perspective flattens, good for faces and the final two-shot | `mm` at the start and end of the shot |

Three vanishing points need the camera tilted up or down (the verticals converge too). Four or five need the curvature written in the prompt on top of the guide frame.

Measured on VERA vs NINA: in words alone, the curvature did not always come back. The gym sheet asked for "steep three-point perspective" and got it. The rooftops sheet asked for "extreme high-angle fisheye perspective" and came back at eye level ([03 sheets](03-sheets.md)). The guide frame from the blockout is what carries the angle, and the words add the curve on top of it. Keep the curve on a fixed frame or on the fighter, too: a lens trick that moves over a city bent the buildings ([07 traps](07-traps.md)).

## Cinema composition, shot by shot

Every guide frame is a composition, not only an angle. Check these five for each shot before exporting it, and write them in [the shot composition sheet](../assets/templates/shot_composition.md). The template's **Thirds and horizon** button (key `g`) draws the grid and the horizon over the view; they never go into the exported frames.

| Rule | What to check | In a fight |
|---|---|---|
| **Thirds** | the eyes, the fist or the point of impact sits on a third line or a crossing, not in the dead centre | centre only on purpose: the symmetrical face-off, the head-on crash zoom |
| **Leading lines** | the lines of the set (tiles, rooftops, ropes, glass frames, speed lines) run toward the subject or the hit | the vanishing points sit on or near the impact, so the eye lands where the blow lands |
| **Three planes** | something in the foreground, the fighters in the middle, the world behind | foreground posts, debris, clouds or antennas; they also give the parallax that keeps the camera feeling in motion |
| **180-degree axis** | each fighter keeps their side of the frame from shot to shot; the camera stays on one side of the line between them | write it in the brief (who holds left, who holds right); cross it only on screen, when they pass each other, never at a cut |
| **Look room** | space in front of where a character looks or moves, more than behind them | the incoming fighter enters into open space; take the space away only to show someone trapped |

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

- Every impact beat has a reference with more than three vanishing points, kept as a link with a line on what was taken from it.
- Every shot has its line in the shot composition sheet: thirds, leading lines, three planes, axis, look room, horizon, camera height and lens.
- The slowest moment inside any shot is above zero: the camera never stops.
- At every cut, entering speed divided by leaving speed is between 0.8 and 1.25.
- One guide frame per shot exported, named `act<N>_a.png`, `_b.png`, `_c.png`.
- Both fighters in frame wherever the shot is about both of them.
