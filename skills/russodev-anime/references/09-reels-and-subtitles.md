# 09. Reels 9:16 and subtitles

## Make the vertical: AI reframe or a new 9:16 generation

The director's rule for the vertical of a generated scene: "era para ter feito o 9 por 16 no AI reframe ou gerado outro em 9 por 16". There are two ways, and both are shown to the owner before anything is thrown away.

| Way | How | Cost seen on 19/12/2026 |
|---|---|---|
| **Higgsfield AI reframe** | the reframe workflow on the approved 1080p take, to 9:16 1080p; it draws what the 16:9 frame did not show | 99.75 credits for a 7.58 s take (`higgsfield generate cost workflow reframe --duration 7.58 --resolution 1080p`) |
| **New 9:16 generation** | the same model, the same approved sheets as references and the same prompt, with `aspect_ratio` 9:16; draft at 480p, then finalize the draft the owner picks | same price as 16:9: 7 credits for a 7 s draft, then 20 to finalize it |

**Check it side by side.** A reframe can redraw the scene. On our act 3 take it changed the floor (dirt instead of the rooftop), the poses and framing (full bodies) and the length (8.04 s instead of 7.58 s). Put the vertical next to the original, frame by frame, and show both to the owner with what changed. They decide; a new generation in 9:16 is the next try if the reframe does not serve.

**A paid generation is never thrown away unseen.** We rejected that reframe ourselves, before the director saw it, and replaced it with the 16:9 take cut in two halves stacked on top of each other. That was a mistake, not a method: the director did not understand the cut and wanted the reframe or a new 9:16 generation. Do not cut the 16:9 frame into halves or shrink it into a band for the vertical of a generated scene.

## Safe area

On a 1080 x 1920 frame, keep every subtitle, title and logo between x 120 and 960 and y 220 and 1500. Instagram crops and covers the rest with its interface.

## Subtitles as SRT, never baked into the generation

The prompt says "no subtitles". Subtitles are written in the edit from the transcription of the chosen take (step 6): Japanese first, the translation below.

```text
1
00:00:05,860 --> 00:00:07,120
まだ終わってないよ。
Ainda não acabou.
```

Import the SRT into the editor's caption track and style it there, so the text stays editable. Burn it in only at export, if the platform needs it.

## How the VERA vs NINA Reel was built

The film was published inside a talking-head Reel in which the director explains how it was made. The anime is the subject, not the whole video. What went on the timeline, on top of his own edit (his tracks were never touched):

| Track | What | Numbers |
|---|---|---|
| V1, A1 | his talking head and voice | untouched |
| V4 | the act 3 line in 9:16, full screen, as a pause in the talk ("como se fosse uma pausa e depois voltar pro vídeo") | 1.44 s, from 6.106 s of the take; the clip carries no audio because the line already plays in his A4. The published insert was the two-halves cut; the director later rejected it as method (see above) |
| V4 | a 1.1 s reaction clip filling a gap, over a blurred copy of itself | no black frame left in V1 |
| A3 | a boom on the reaction clip's cut, a whoosh on the call to action | -6 dB and -8 dB, peaks on the cut |
| Captions | the talk, from a Whisper medium transcription | 52 blocks, up to 22 characters, one line, hidden while the call to action is on screen |
| Captions, second track | VERA's line | "まだ終わってないよ。 / Ainda não acabou." over the 9:16 insert |
| Markers | one per section of the talk, timed from the transcript | his own markers kept |
| Call to action | "COMMENT ANIME": the word ANIME in a comment triggers a DM with the Higgsfield link and this skill | the editor animates it; ours were rejected |

The screen recordings and the call-to-action animation made by the agent in that session were rejected ("muito abaixo da régua de qualidade"); they are not a model. The Reel was published on 19/12/2026: [the post on Instagram](https://www.instagram.com/p/DhJbTe3BsG2/).

## The post caption

If the Reel is part of a paid campaign, write the caption from the campaign brief's posting guidelines. Ours was rejected once by the campaign panel for "missing the required campaign text": it had the brand's name instead of its @ handle, a full-width at sign (U+FF20) that does not become a mention, and the hashtag in lower case. The second caption, with a plain ASCII @ and the hashtag exactly as written in the brief, passed.

## Gate

- The 9:16 came from the AI reframe or a new 9:16 generation, and was shown to the owner next to the original, with what the reframe changed (floor, poses, length).
- No paid generation was discarded before the owner saw it.
- Every text sits inside x 120 to 960, y 220 to 1500.
- The SRT times match the transcription of the take, to the frame; caption blocks of up to 22 characters, in a font that draws Japanese.
- A campaign caption matches the brief word for word: handle with an ASCII @, hashtag as written.
