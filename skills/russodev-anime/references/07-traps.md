# 07. Measured traps

Each row happened in VERA vs NINA unless it says "ITOKIRI" (Higgsfield's own film, from their guide). Run the checks on every round.

| Trap | What we saw | Fix | Check |
|---|---|---|---|
| Dolly zoom over a city | "teve uma leve distorção de lente... os predios se movimentam errado": buildings bent and wobbled | ask for an anime multiplane: characters keep their size while a flat painted background scales as one rigid layer, "every building stays straight, vertical and rigid, no lens distortion, no warping, no wobble"; or do the vertigo in the edit | `check_prompt.py` warns on "dolly zoom" or "vertigo" without "multiplane" or "rigid"; watch every vertical line in the background |
| Space flip | "Nesse último que você fez, elas estavam fora da vidraça...": out of the glass box in one shot, inside in the next | a SPACE RULE line: who is where until which event, and what must be visible behind them | read each draft for position, not only for action |
| Recut inside a take | the first assembled cut chopped takes into pieces: "nao ficou bom essa v01, cheio de erros", then "ficou horrivel na timeline, voce cortou tudo errado" | takes go in whole; trim heads and tails only; lay every option on the timeline and let the editor build it ("só coloca todos os trechos na timeline, as opcoes de cada um e eu vou montando") | count the edit points inside each take: zero |
| XML round trip | re-importing an exported XML moved one audio clip 4 frames early and turned a crossfade into a fade out | duplicate the approved sequence and use Replace With Clip inside it | `compare_sequences.py old.xml new.xml` must report no differences except file names; on our files it flagged the moved in point (15 to 19) and the lost crossfade |
| Finalizing before the edit | four 1080p finals made before the edit; none made the cut | finalize only the takes the edit picked | the manifest has no 1080p without a verdict "in the cut" |
| Reframe model for 9:16 | Higgsfield Reframe (99.75 credits) redrew the scene: full bodies, a dirt floor, 8.04 s instead of 7.58 s | crop or band the original pixels instead (step 9) | compare the 9:16 frame against the 16:9 frame: same drawing, same duration |
| English line | "Gotcha!" in an anime fight | Japanese only, with a feeling (step 6) | no Latin letters in quoted speech |
| Magenta skin on a P3 screen | skin looked magenta in the editor ("pele ta mais magenta") | not solved. The file decodes the same in ffmpeg (skin within 3 levels) and the 1080p matches the 480p (within 1). The likely cause is the editor's display colour management, not the file | sample skin in ffmpeg before you grade anything; compare on a second screen |
| `ip_detected` | never observed: we never uploaded anyone else's frames and never named a title | keep it that way: describe the style in words | `check_prompt.py` blocks franchise and studio names |
| Face drift (ITOKIRI) | the heroine's eyes came out large and round | add two face close-ups to the references and name the features in every prompt | compare faces in every close-up against the sheet |
| A wound disappears (ITOKIRI) | an injury from an earlier scene was gone | a "body in this scene" block in every later prompt | list body state per scene in the brief |
| Flashes on every hit (ITOKIRI) | impact flashes everywhere | name the one hit that gets a flash; remove the others in the edit | step through every hit frame by frame |
| A stray note (ITOKIRI) | a musical tone slipped into takes that asked for no music | listen to each take alone; one score across the whole edit | solo each take's audio before mixing |
| Prompt over the limit (ITOKIRI) | the scene did not fit | split at a natural cut and carry the same references and continuity into both prompts | `check_prompt.py` length check |
| Reveal too early (ITOKIRI) | a story clue visible before its moment | mark the first frame that gives it away; regenerate only that shot | review notes by timecode; replace only the marked shots |
