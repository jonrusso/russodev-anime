# 05b. Route B: Anime Studio video (official; one artifact test by us, no film yet)

This page summarizes Higgsfield's own framework: the `/anime-studio` preset in the MCP connector and their guide [How to make an anime episode with Higgsfield MCP in Claude](https://higgsfield.ai/guides/itokiri-anime), where their team made ITOKIRI, a 4.5-minute film with 23 scenes and 268 generations. We have not made a film with this route yet; the director ran one test of it against the 480p artifacts of Kling 4.5 (below). Load `/anime-studio` before you plan: its rules are the source and they change.

## Anime Studio is Kling 4.5 with a studio around it

The model card, read through the connector on 19/12/2026 (`models_explore`, `animation_studio_video`), says it plainly: Anime Studio "draws one hand-drawn anime clip per take, rendered by Kling 4.5 from a prompt Animation Studio writes for it". So Route B runs on the same video model as Route A. What changes is what the studio does around it, and that is where the director saw the difference. In the Reel about this film he says the Anime Studio "está resolvendo vários problemas de artefatos que acabam gerando em gerações de 480p" (is solving several of the artifact problems that 480p generations end up with).

**In the director's test, three layers cleaned up the 480p artifacts:** the prompt the studio writes for Kling 4.5, the drawings a second (`fps`) and the redraw of a first frame that is not anime. Style and palette were not among them. Higgsfield does not present Anime Studio as an artifact fixer; this is what worked in his test. He did not list which artifacts he saw, so the last column is our reading of our own Route A traps, not a measure.

| Layer of Anime Studio (documented) | What it does | In the director's test | Kling 4.5 problem it likely targets (our reading) |
|---|---|---|---|
| The studio writes the Kling prompt | your scene text is rewritten into the prompt Kling receives, with the anime direction (`fight`, `thriller`...) | **cleaned the 480p artifacts** | prompts that drift from anime into a generic look; in Route A we wrote every technique by hand (held poses, smears, impact frames) |
| `fps` 24, 16, 12 or 8: "new drawings a second, applied to the rendered clip" | real held drawings, as in TV anime (12 = on twos) | **cleaned the 480p artifacts** | in-between frames that melt and wobble on fast moves, which no anime has |
| `start_image` "redrawn in the style first when it is not anime" | a non-anime frame is redrawn in the chosen style before it moves | **cleaned the 480p artifacts** | a blockout or photo frame leaking its look into the take |
| Built-in `style` preset and `palette` on video | the same ink, era and shading as the sheets; "without a preset each request settles its own line and color" | not among the layers that cleaned them | line weight and colour changing from take to take |
| One reference sheet the studio assembles and trims itself | up to 10 pictures drawn into one sheet the clip opens on, then cut off | not asked | leftover reference frames; faces drifting from the sheets |
| 480p draft, 1080p from the same `draft_job_id` | the same as Route A | not asked | the softness and blocks of the 480p are compression; the 1080p re-renders them (measured in Route A) |

To use it: keep the studio's own prompt writing (send your scene, do not fight its rewrite), pick `fps` 12 or 8 for held drawings, and when the first frame comes from a blockout or a photo, send it as `start_image` so the studio redraws it in the style before it moves.

The `/anime-studio` finishing notes also mention an **Auto Cleanup** pass that never runs by itself: check that it is in the model catalog before you count on it, and ask for it only if your user wants it.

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
