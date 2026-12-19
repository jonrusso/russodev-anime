# 05b. Route B: Anime Studio video (official, not yet tested by us)

This page summarizes Higgsfield's own framework: the `/anime-studio` preset in the MCP connector and their guide [How to make an anime episode with Higgsfield MCP in Claude](https://higgsfield.ai/guides/itokiri-anime), where their team made ITOKIRI, a 4.5-minute film with 23 scenes and 268 generations. We have not made a film with this route yet. Load `/anime-studio` before you plan: its rules are the source and they change.

## What the model takes

`animation_studio_video`, as documented on 19/12/2026:

| Field | Values |
|---|---|
| Duration | 3 to 45 s per scene |
| Resolution | 480p draft by default, 1080p final; finalize with `draft_job_id` only |
| References | 1 to 10 images tagged `@image1` ... `@image10` in the prompt, or `start_image` with an optional `end_image`; never both kinds in one call |
| Style | built-in style id only (the same family as the sheets), plus `palette` |
| Tempo | numbered shot ranges need `tempo: Auto` |
| Direction | `fight`, `thriller`, `family`, `romance` |
| Frame rate | 24, 16, 12 or 8 fps |
| Sound | `sound: true` or `false`; `language: ja` (default) or `en` |
| Prompt | up to 5,000 characters; keep under about 4,600 |

## How the official prompt is built

The preset orders the prompt in blocks: SOUND, SETTING and REFERENCES, the premise, CHARACTERS, EDITING, LOOK, numbered SHOTS (`1 (0-4s) ...`) and TALK. The ITOKIRI prompts add blocks that do the same jobs as our Route A lines:

| Their block | Our Route A line | Job |
|---|---|---|
| INPUT MAP | the reference table and "as in <<<image_N>>>" | says what each image is for, and that a character image gives the design, not the pose |
| POSITIONS, CAMERA RULE | SPACE RULE | who is where; the camera stays on one side |
| LOOK, ONE HAND ONE LINE | Style line | the drawing, the same in close-ups and wide shots |
| HER BODY IN THIS SCENE | (we had none) | wounds and fatigue carried from earlier scenes |
| DIALOGUE, AUDIO | Audio, "Spoken Japanese only" | lines with a feeling, production sound, no music |
| POSITIVE CONSTRAINTS | the last identity line | counts and bans that every frame obeys |

## Fight direction, in short

From the preset's fight and weight notes, paraphrased:
- About 8 or 9 shots in 45 s, each 4 to 7 s. Every hit has a load, a contact and a recovery.
- Two or three contrasting ink frames on the hardest hit only, with the effect kept off the contact point so the hit still reads.
- A body camera that moves with the fighters. No whip pans, inversions or flashes across the decisive grip or strike.
- For an open brief the default style is Modern TV; for fights the styles table points to Shounen Action or Dark Sakuga.

## The reference sheet as the start frame (ITOKIRI technique)

For each scene they built one sheet of numbered panels on a dark background (2520 x 1080 for 21:9): the characters, the place, its light, and two close-ups of the heroine's face. The sheet went in as the start image. The prompt said: hold the sheet still for the first 6 frames, then hard cut into the film; the panels are design only; and an INPUT MAP said what each panel is. In the edit they trimmed every take to its first frame of film, checking frame by frame because the hold length varied.

## Episodes in parallel

They approved a 45 s pilot first, then ran the other episodes at once with the same brief and sheets. Every scene prompt carried its own context, so a scene never depended on another one still generating. Three takes per scene: 69 sent, 63 returned. In the connector, `generate_video_batch` sends a batch; the preset's sequence notes plan the joins between scenes and check them with its own scripts in Higgsfield's sandbox.

## Our mapping, if you take Route B for this film

- Act 1, 2 and 3 become three scenes of 6 to 7 s, or one 20 s scene with numbered shots and `tempo: Auto`.
- VERA and NINA sheets, the location and two face crops go in as `@image1` to `@image5`, with an INPUT MAP.
- `direction: fight`, `language: ja`, `sound: true`, the style id from step 2.
- The SPACE RULE, the single flash and the one line per act stay as written in Route A.
- Quote with `estimate_video_cost` first. We have no prices of our own for this model.

## Gate

- `/anime-studio` was loaded in this session and its current limits were read.
- `python3 scripts/check_prompt.py scene.txt --route anime-studio --refs 5 --duration 20` passes.
- The quote was shown and approved. Job ids go in the manifest.
