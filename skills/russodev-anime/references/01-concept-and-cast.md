# 01. Concept, cast and brief

## What to do

1. **Say the fight in one sentence:** who wants what, and what changes by the last frame. VERA vs NINA: "A loud fighter and a calm one go through a rooftop gym, the sky and a glass box, and the fight is still not over." The last line of dialogue pays off that sentence.
2. **Split it into three acts of 6 to 7 s.** Each act has one place and one idea. Ours: (1) the fall, inside a rooftop gym; (2) the sky, freefall over the city; (3) the impact, fist against heel and a glass box bursting. One act is one call in Route A and roughly one scene in Route B.
3. **Design two original characters you can tell apart at a glance.** Give each one an age, a build, a silhouette, one fixed detail that never leaves them and one identity colour.

   | | VERA | NINA |
   |---|---|---|
   | Age, build | 19, lean and athletic | 17, slim and fast |
   | Silhouette | black chin-length bob with a lime under-layer | low ponytail, oversized track jacket |
   | Fixed detail | chunky lime fingerless MMA gloves | round gold wire glasses that never fall |
   | Colour | lime | sky grey with orange stripes |
   | Attitude | feral toothy grin, shouts | half-lidded calm stare, one word |

   Opposite temperaments make every exchange readable without dialogue.
4. **Write the style as technique, never as a title.** Line weight ("crisp thick-to-thin black ink contours with a thin white outer keyline"), fills ("flat saturated cel fills with hard two-tone shadows"), hair ("glossy hard-edged highlight bands"), eyes ("bright irises with ring catchlights"), and how the action is drawn ("held key poses then fast snaps on ones, smear frames, speed lines"). This is all the model needs; a name adds risk and nothing else.
5. **Write the brief.** Higgsfield's own anime guide keeps one brief per project that sets the rules every scene follows, and repeats in each prompt what that scene needs. Do the same with [the brief template](../assets/templates/brief_template.md). Minimum sections:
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
