# 01. Concept, cast and brief

## What to do

1. **Say the fight in one sentence:** who wants what, and what changes by the last frame. VERA vs NINA: "A loud fighter and a calm one go through a rooftop gym, the sky and a glass box, and the fight is still not over." The last line of dialogue pays off that sentence.
2. **Split it into three acts of 6 to 7 s, three beats each, with the camera written per beat.** Each act has one place and one idea. One act is one call in Route A and roughly one scene in Route B. Our plan, before any image:

   | Act | Time | Beat | Camera |
   |---|---|---|---|
   | 1 The fall | 0-2 | camera stuck to the gym ceiling, gravity flipped: VERA drops at the lens, lime fist foreshortened; NINA small on the tiles below | vertical from above |
   | | 2-4 | three hits traded in the air, the camera turns 180 degrees around them, a jolt on each hit | orbit with roll |
   | | 4-6 | NINA dodges and her heel sends VERA through the skylight | low, looking up |
   | 2 The sky | 6-9 | both in freefall over the city, VERA grabs NINA's collar | spiral flight around them |
   | | 9-11 | the camera passes under them against the sun, punches with smears | flying against the fall |
   | | 11-13 | NINA lands on a water tank and changes direction | whip pan |
   | 3 The impact | 13-15 | both launch, crash zoom on the fists | crash zoom |
   | | 15-17 | the clash: a ring shockwave across the roofs | high aerial |
   | | 17-20 | silence; each on a ledge, gloves and glasses intact, half a smile | rising crane |

   Three rules from that plan held for the whole film: action in the first second, no still pose longer than 0.5 s, one beat per shot. Before the camera column is final, look for impact references with more than three vanishing points; see [04](04-camera-blockout.md).
3. **Design two original characters you can tell apart at a glance.** Give each one an age, a build, a silhouette, one fixed detail that never leaves them and one identity colour.

   | | VERA | NINA |
   |---|---|---|
   | Age, build | 19, lean and athletic | 17, slim and fast |
   | Silhouette | black chin-length bob with a lime under-layer | low ponytail, oversized track jacket |
   | Fixed detail | chunky lime fingerless MMA gloves | round gold wire glasses that never fall |
   | Colour | lime | sky grey with orange stripes |
   | Attitude | feral toothy grin, shouts | half-lidded calm stare, one word |

   Opposite temperaments make every exchange readable without dialogue.
4. **Write the style as technique, never as a title.** We studied two reference images for how they were drawn, kept their characters and clothes out, and never uploaded them. Line weight ("crisp thick-to-thin black ink contours with a thin white outer keyline"), fills ("flat saturated cel fills with hard two-tone shadows"), hair ("glossy hard-edged highlight bands"), eyes ("bright irises with ring catchlights"), and how the action is drawn ("held key poses then fast snaps on ones, smear frames, speed lines"). This is all the model needs; a name adds risk and nothing else.
5. **Quote the plan before any image.** Ours was quoted at 113.5 credits: four sheets, six manga pages we never made, two drafts per act and three 1080p finals. The film ended at 533.5 after the budget was opened ("pode gastar a vontade, força total") and the rounds multiplied; see [10 costs](10-costs.md).
6. **Write the brief.** Higgsfield's own anime guide keeps one brief per project that sets the rules every scene follows, and repeats in each prompt what that scene needs. Do the same with [the brief template](../assets/templates/brief_template.md). Minimum sections:
   - Look: line, fills, the few colours that appear in every shot.
   - World: what the fight can break and how it breaks (glass in hard-edged cel shards, dust as cel chunks).
   - Space: where each fighter stands, which side of the frame each one holds; the camera does not cross that line unless they pass each other on screen.
   - Rhythm: hold, snap, hold. Pose before the hit, smear, pose after.
   - Faces: the features that must never change.
   - Body state: wounds, torn clothes, exhaustion, carried into every later shot.
   - Sound: what each act sounds like, the one line per act, no music in the takes.

## Prompt model (character, for step 3)

```text
<NAME>, <age>-year-old <origin> <role>, original character. <Hair shape and colour>,
<eyes and catchlight>, <expression>. <Clothes>. Fixed detail: <the one thing that never
leaves them>. <Build>, adult proportions, small head on shoulders.
Drawing: crisp thick-to-thin black ink contours with a thin white outer keyline, flat
saturated cel fills with hard two-tone shadows, glossy hard-edged highlight bands on the
hair, bright irises with ring catchlight, high-key near-white background.
No text, no logos.
```

## Gate

- The sentence, the three acts and both characters fit on one screen.
- `python3 scripts/check_prompt.py --names-only brief.md` finds no franchise, character or studio name.
- No frame from anyone else's work is planned as a reference. If a style reference matters to you, look at it, then describe it in words.
- The brief exists and every later prompt can be checked against it.
