---
name: russodev-anime
description: Plans, prompts, generates and edits a short anime fight film on Higgsfield the way @russodev made VERA vs NINA (19.7 s, 5 takes, about 2 hours). Original cast with the style written in words, an Anime Studio style test and locked sheets, a Three.js camera blockout, Kling 4.5 Preview References drafts at 480p in batches, 1080p only for the takes the edit kept, spoken Japanese, the measured traps, an edit with whole takes and J and L cuts, and a 9:16 vertical by AI reframe or a new 9:16 generation with JP and PT subtitles. Also maps the official Higgsfield Anime Studio route, the MCP connector and the CLI. Use it whenever someone wants an anime, sakuga or fight short made with AI video, mentions Kling 4.5, Higgsfield Anime Studio, Anime Cast or /anime-studio, wants character or location sheets for a video model, a blockout before generating, Japanese lines in a generated clip, or a Reels cut of an anime film, even without naming the skill.
license: Apache-2.0
compatibility: Python 3.10+ and ffmpeg/ffprobe for the scripts, Pillow for the contact sheet. A Higgsfield account through the MCP connector, the site or the higgsfield CLI. A modern browser for the Three.js blockout. Premiere Pro or another editor for the cut.
metadata:
  version: "0.1.4"
  author: "russodev"
---

# Anime fight films on Higgsfield

A video model guesses everything you leave open: who the characters are, where the camera goes, what they say, how long a hit holds. This skill closes those guesses in cheap steps and spends video credits in small batches you can compare. It is the method behind VERA vs NINA, a 19.7 s rooftop fight made on 19/12/2026: two original fighters, three acts, five takes in the final cut, about two hours from the first sheet to the last 1080p.

## Pick the route

Steps 1 to 4 and 6 to 9 are the same in both routes. They differ only in the video model at step 5.

| | Route A: Kling 4.5 References (what we did) | Route B: Anime Studio video (Higgsfield's official framework) |
|---|---|---|
| Model | `kling_4_5_preview`, References mode | `animation_studio_video`, rendered by Kling 4.5 with the studio's prompt writing, style preset, held drawings (`fps`) and reference sheet on top |
| Shape | one act per call, 6 to 7 s, cut later | one scene per call, 3 to 45 s, shots numbered inside the prompt |
| References | sheets, blockout frames and draft frames as `<<<image_N>>>` | `@image1` to `@image10`, or a numbered reference sheet as the start frame |
| Control | every image and every word is yours | built-in style, palette, tempo, `direction: fight`, fps, `language: ja`, sound |
| Evidence | tested: 37 drafts, 9 finals, one finished film | documented by Higgsfield and shown in their ITOKIRI guide; one artifact test by the director, no film yet |
| Reference | [05a Kling drafts and finals](references/05a-kling-drafts-and-finals.md) | [05b Anime Studio video](references/05b-anime-studio-video.md) |

Pick A when you want to steer each act with your own frames and the camera from a blockout. Pick B when you want longer scenes, many episodes in parallel and Higgsfield's own fight direction; in the director's test, three Anime Studio layers cleaned up the 480p artifacts of Kling 4.5: its own prompt, the drawings a second (`fps`) and the redraw of a non-anime first frame; style and palette were not among them ([05b](references/05b-anime-studio-video.md)). The sheets in both routes come from Anime Studio's image models, which is what we used. Setup for the MCP connector, the CLI and the official Higgsfield skills: [00 setup and routes](references/00-setup-and-routes.md).

## The nine steps

Steps 2, 3, 5 and the 1080p in step 8 cost credits. Everything else is free.

| Step | Output | What we paid | Gate before moving on |
|---|---|---|---|
| 1. Concept, cast, brief | the fight in one sentence, two original characters, a brief with the rules every shot follows | none | no franchise, character or studio name anywhere; style written as technique |
| 2. Style test | one character sheet in two Anime Studio styles | 2 sheets, 3.5 credits | the user picks one style by eye, side by side |
| 3. Sheets | character and location sheets in the chosen style, 2K | 1.75 credits each | the user approves each sheet; approved sheets are locked |
| 4. Camera references and blockout | anime drawings with more than three vanishing points for the impact shots (Pinterest); horizon, camera height and lens per shot; a Three.js previz of every shot, 3 guide frames per act | none | every impact beat has its reference, kept as a link; every shot passes the composition sheet (thirds, leading lines, three planes, 180-degree axis, look room); no shot starts or ends with the camera stopped; speed matches at every cut |
| 5. Drafts | 480p drafts in batches of 5 per act | 1 credit per second | `scripts/check_prompt.py` passes; cost quoted and approved; contact sheet built |
| 6. Japanese lines | one short line per act, with a reason and a feeling | none (inside step 5) | every spoken word is Japanese and makes sense in the scene |
| 7. Traps | the checks in [07 traps](references/07-traps.md) on every round | none | no bent buildings, no space flip, no stray flash, audio checked |
| 8. Edit, then 1080p | every take laid whole on the timeline, the editor picks and trims; J and L cuts, Constant Power fades; 1080p of the picked takes only | 17.5 (6 s) or 20 (7 s) per take | `scripts/same_take.py` confirms each 1080p is the picked draft; `scripts/compare_sequences.py` passes after the media swap; loudness measured |
| 9. Reels and post | 9:16 by Higgsfield AI reframe or a new 9:16 generation with the same sheets and prompt, JP and PT subtitles as SRT, the caption of the post | reframe 99.75 for 7.58 s; a 9:16 draft costs the same as 16:9 | the vertical is checked side by side with the original and shown to the owner; no paid generation dropped unseen; every text inside the safe area; a campaign caption matches its brief |

Load only the reference for the step you are on:

| Step | Reference |
|---|---|
| 0 | [setup and routes: MCP, CLI, official skills](references/00-setup-and-routes.md) |
| 1 | [concept, cast and brief](references/01-concept-and-cast.md) |
| 2 | [style test](references/02-style-test.md) |
| 3 | [character and location sheets](references/03-sheets.md) |
| 4 | [camera references and blockout in Three.js](references/04-camera-blockout.md) |
| 5 | [A: Kling drafts and finals](references/05a-kling-drafts-and-finals.md) or [B: Anime Studio video](references/05b-anime-studio-video.md) |
| 6 | [Japanese dialogue](references/06-japanese-dialogue.md) |
| 7 | [measured traps](references/07-traps.md) |
| 8 | [the edit](references/08-edit.md) |
| 9 | [Reels 9:16, subtitles and the post](references/09-reels-and-subtitles.md) |
| Any | [real costs, take by take](references/10-costs.md) |

The VERA vs NINA prompts (sheets, the three acts, the synthesis round, the 1080p call) are in [assets/examples/vera-nina-prompts.md](assets/examples/vera-nina-prompts.md). Templates: [film plan](assets/templates/film_plan.json), [brief](assets/templates/brief_template.md), [job manifest](assets/templates/manifest_template.md), [shot composition sheet](assets/templates/shot_composition.md) and the [blockout](assets/blockout/blockout_template.html).

## Rules that change outcomes

1. **Your own cast, the style in words.** Name no anime, game, character or studio in a prompt and upload no frame of someone else's work. Higgsfield can refuse content it reads as a known franchise (`ip_detected`), and a film built on someone else's characters is not yours to publish. Describe the drawing: line weight, keyline, cel shadows, hair highlights, catchlights, foreshortening.
2. **Write a brief before the first image.** One page with the rules every shot follows: the look, the world, which side of the line each fighter holds, the rhythm of a hit, the faces, the body state, the sound. Every prompt repeats what it needs from it; no prompt relies on another take.
3. **Pick the style before the cast grows.** One sheet of one character in two styles, chosen side by side. Changing style after five sheets means redoing five sheets.
4. **Approved sheets are locked.** Every take references the same files. Never paint over a sheet to fix a take; make a new one and approve it again. When a face drifts, add a face close-up as a reference instead of rewording the prompt.
5. **Block the camera before you generate.** Start the impact shots from anime drawings with more than three vanishing points: they are what makes a hit come out of the screen. Keep them as links. Compose every guide frame like a film shot: thirds, leading lines, three planes, one side of the 180-degree axis, room in front of the look. The camera never starts or ends a shot stopped, and its speed at the end of a shot matches the start of the next. In Route A the blockout becomes three still frames per act plus words.
6. **Draft in batches, compare, then spend on 1080p.** Five 480p drafts per act, same prompt, side by side. The best shots come from different drafts: a later round can borrow the drawing of one draft and the impacts of another, named by role in the prompt.
7. **1080p only for what the edit kept.** Finalize with the draft's own job (`draft_job_id` and `resolution` only; anything else returned an error). Four takes finalized before the edit made none of the cut: 77.5 credits for nothing.
8. **Every spoken word is Japanese, with a reason and a feeling.** An English "Gotcha!" was rejected on sight. One short line per act, tied to an action, with the emotion written next to it, and "no subtitles" in the prompt; subtitles go in the edit.
9. **Write the space down.** Say where each character is in every beat ("INSIDE the glass box until it bursts"). Without it a take showed them outside the box, then inside.
10. **No dolly zoom over a city.** The lens trick bent the buildings. Ask for an anime multiplane (the characters keep their size while a flat painted background scales as one rigid layer) or do the vertigo in the edit.
11. **One flash, on the decisive hit.** Name the hit that gets the inverted impact frame. Higgsfield's fight notes and their ITOKIRI cut both keep flashes off every other hit and off cuts. Our act 1 asked for a flash on each of three hits and still made the cut, so treat this as their rule, checked by us only as a warning.
12. **Takes go into the edit whole.** A take already has its own cuts and rhythm. Trim the head (12 to 26 frames of settling) and the tail at the gesture that leads into the next shot; never chop the middle. When a person edits, lay every option on the timeline and let them build the cut.
13. **Never round-trip the edit through XML.** Re-importing an exported XML shifted one audio clip by 4 frames and turned a crossfade into a fade out. Duplicate the approved sequence, replace the media inside it, then compare.
14. **Cost needs consent.** Quote the whole plan first, and quote again whenever a round is added (`estimate_video_cost` in the connector or `higgsfield generate cost`). Wait for an explicit yes, record the job id. A job already sent is polled, never sent again. Our plan was 113.5 credits; the film cost 533.5.
15. **A paid generation is never thrown away unseen.** Show it to the owner, next to what it should match, with what is wrong in it. We dropped a 99.75 credit reframe on our own and replaced it with a cut the director did not want.

## Project state

One folder per film: `plan.json` (from the template), `brief.md`, `sheets/`, `blockout/`, `drafts/`, `finals/`, `edit/` and `manifest.md` with one line per job (model, mode, reference order, prompt file, duration, resolution, credits, job id, verdict). Re-read the manifest before sending anything. Prices and limits change: check them at the time of the job.

## Scripts

Local and free. See [scripts/README.md](scripts/README.md).

| Script | Use |
|---|---|
| `check_prompt.py` | gate for a Route A or Route B prompt: image tags in order, time ranges cover the duration, Japanese-only speech, no subtitles or logos, no franchise or studio names, dolly zoom warning, length |
| `drafts_sheet.py` | contact sheet of N drafts, one labelled row per draft, for side-by-side choice |
| `same_take.py` | confirms a 1080p final is the same take as its 480p draft (PSNR on sampled frames) |
| `compare_sequences.py` | compares two Final Cut Pro XML exports clip by clip (start, end, in, out, file, transitions) |

## Honest limits

- Video models follow these rules as intent, not as a contract. Watch every take at full speed, then frame by frame at every cut.
- Route B is written from Higgsfield's documentation and guide; we have not generated a film with it yet.
- The numbers come from one film on one day. They are evidence, not a price list.
- `ip_detected` was a precaution in this film, never observed: we never uploaded anyone else's frames.
- The magenta skin on a P3 screen is a measured symptom with an unconfirmed cause ([07 traps](references/07-traps.md)).
- The scripts do not generate images or video. Credits and accounts are yours.
