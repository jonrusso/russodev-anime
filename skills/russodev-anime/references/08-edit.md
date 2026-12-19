# 08. The edit

![The five takes of the final cut](../../../docs/images/film-five-takes.jpg)

## How the final cut was built

The person who directed the film edited it in Premiere Pro from the 480p drafts, in 40 minutes. Read from the project's autosaves, this is what the cut is:

| # | Take (round) | On the timeline (frames) | Used from the take | What it shows |
|---|---|---|---|---|
| 1 | act 1, draft B (v02) | 0 to 130 | 22 to 152 | the gym exchange, VERA falls, gets up, NINA kicks her through the ceiling |
| 2 | act 2, draft A (v03) | 130 to 229 | 19 to 118 | the sky, white impact, VERA laughing |
| 3 | act 2, draft D (v02) | 229 to 266 | 107 to 144 | NINA crouched on the water tank, jumps |
| 4 | act 2, draft B (v03), on V3 | 266 to 302 | 141 to 177 | whip toward the sun, VERA dives out of it (a 1.5 s insert) |
| 5 | act 3, draft A (v04) | 302 to 472 | 12 to 182 | fist against sneaker, the glass box bursts from above, landing, final two-shot |

Five shots, 473 frames at 24 fps, 19.7 s. Three of the five come from the second or third round of an act; none comes from the takes that had been finalized at 1080p in advance.

## What to do

1. **String-out.** Put every take of every act on V1, whole, in act order, each with a marker that names it. Ours had 39 (act 1: 11, act 2: 12, act 3: 16), the 1080p finals first and the 480p drafts scaled to 226 % to fill 1920 x 1080. Turn on Sequence > Linked Selection so picture and sound move together. Nothing is cut yet.
2. **Pick by energy and drawing.** Lift the chosen part of each take to V2. Choose by how the hit reads and how the characters are drawn, not by which round is newer.
3. **Trim the head and the tail only.** Kling spends 12 to 26 frames settling at the start of a take; cut them. End the take on the gesture that leads into the next shot. Never cut inside the take: its internal cuts are already the shot list.
4. **Join by an action that leaves and enters.** Roof breaks, then sky. NINA jumps, then VERA dives out of the sun. The dive, then the fist in the face. The bridge between acts is movement, not colour.
5. **Insert on the track above.** For a turn between acts, lay 1.5 s of another take on V3 over the end of the shot below instead of cutting the shot below.
6. **Sound with J and L cuts.**
   - 4-frame crossfades on every cut, a 4-frame fade in at the start.
   - L cut: VERA's laugh runs 22 frames under the next shot, with a long fade.
   - J cut: the act 3 sound enters 12 frames before its picture.
   - Every take that overlaps another goes on its own audio track (A2, A3), so each can fade on its own.
   - Use Constant Power for audio crossfades.
7. **Tighten.** Watch the whole cut and remove what repeats. In ours, three middle shots became one insert in six minutes.
8. **Brand marks** sit on their own top tracks for the whole film, never baked into a take.

If a person is editing, the agent's job is to lay the options and the files, not to cut for them. Two automated cuts were rejected before this one was made by hand: three whole takes end to end, then 17 chopped shots in 14.3 s (see [07 traps](07-traps.md)).

## Sound

The film uses only the takes' own audio: voices, hits, wind, glass. No music. Each take that overlaps another sits on its own track (A1 to A3) so it fades on its own, with Constant Power on every audio transition. Measured on the exported film: -24.0 LUFS integrated, true peak -7.9 dBFS, loudness range 7.6 LU. It stayed that low because it went into a talking-head reel and was mixed there; two takes on their own measured -20.3 and -21.9 LUFS. If you publish the film alone, normalize it for the platform (for example about -14 LUFS with the true peak under -1 dBFS) and listen to every hit after.

## Export

H.264, 1920 x 1080, 24 fps, 19.708 s (473 frames), AAC 48 kHz stereo, about 14.5 Mb/s.

## Swap in the 1080p

1. Finalize only the takes on V2 and V3, each through its own `draft_job_id` (see 05a).
2. Prove each final is the take you picked: `python3 scripts/same_take.py draft.mp4 final.mp4` (on our files the same take averaged 32 to 34 dB and two drafts of the same prompt 14 to 15 dB; the gate is 25 dB).
3. Duplicate the approved sequence. In the copy, use Replace With Clip on each draft with its final. The 1080p files are 1888 x 1072, so scale them from 226 % to 101.695 % to fill 1920 x 1080. Check every in point against the approved cut, frame by frame (ours: 22, 19, 107, 141, 12).
4. Export the XML of both sequences and run `python3 scripts/compare_sequences.py approved.xml swapped.xml`. Only the file names may differ.
5. Never rebuild the cut by importing an XML back (see [07 traps](07-traps.md)).

## Gate

- Zero edit points inside any take.
- `same_take.py` passes for every 1080p and `compare_sequences.py` reports only file name changes.
- Audio solo pass: no stray music, no clipped line, every crossfade where the picture cuts.
