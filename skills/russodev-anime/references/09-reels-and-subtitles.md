# 09. Reels 9:16 and subtitles

## Keep the original pixels

A reframe model makes a vertical version by drawing what is missing. On our act 3 take, Higgsfield Reframe (99.75 credits) redrew the scene: full bodies, a dirt floor, a different length (8.04 s instead of 7.58 s). It was rejected. Build the vertical from the frames you approved.

Two layouts that keep every drawn pixel. The 1080p finals are 1888 x 1072.

**Band over a blurred copy** (the whole shot, small):

```bash
ffmpeg -i act3_final.mp4 -filter_complex \
 "[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=20:2[bg];\
  [0:v]scale=1080:-2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2" \
 -c:v libx264 -crf 16 -pix_fmt yuv420p -c:a copy act3_9x16_band.mp4
```

**Face-off split** (when the two characters hold opposite sides of the frame, as in our final two-shot): left half on top, right half below.

```bash
ffmpeg -i act3_final.mp4 -filter_complex \
 "[0:v]crop=iw/2:ih:0:0,scale=1080:-2,crop=1080:960[top];\
  [0:v]crop=iw/2:ih:iw/2:0,scale=1080:-2,crop=1080:960[bot];[top][bot]vstack" \
 -c:v libx264 -crf 16 -pix_fmt yuv420p -c:a copy act3_9x16_faceoff.mp4
```

Check the result frame by frame: a fighter who crosses the middle of the 16:9 frame will jump between the halves.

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
| V4 | the act 3 line in 9:16, full screen, as a pause in the talk ("como se fosse uma pausa e depois voltar pro vídeo") | 1.44 s, from 6.106 s of the take; the clip carries no audio because the line already plays in his A4 |
| V4 | a 1.1 s reaction clip filling a gap, over a blurred copy of itself | no black frame left in V1 |
| A3 | a boom on the reaction clip's cut, a whoosh on the call to action | -6 dB and -8 dB, peaks on the cut |
| Captions | the talk, from a Whisper medium transcription | 52 blocks, up to 22 characters, one line, hidden while the call to action is on screen |
| Captions, second track | VERA's line | "まだ終わってないよ。 / Ainda não acabou." over the 9:16 insert |
| Markers | one per section of the talk, timed from the transcript | his own markers kept |
| Call to action | "COMMENT ANIME": the word ANIME in a comment triggers a DM with the Higgsfield link and this skill | the editor animates it; ours were rejected |

The screen recordings and the call-to-action animation made by the agent in that session were rejected ("muito abaixo da régua de qualidade"); they are not a model. The Reel was published on 19/12/2026: [the post on Instagram](https://www.instagram.com/p/DhJbTe3BsG2/).

## The post caption

If the Reel is part of a paid campaign, write the caption from the campaign brief's posting guidelines. Ours was rejected once by the campaign panel for "missing the required campaign text": it had the brand's name instead of its @ handle, a full-width ＠ that does not become a mention, and the hashtag in lower case. The second caption, with a plain ASCII @ and the hashtag exactly as written in the brief, passed.

## Gate

- The 9:16 is the same drawing and the same duration as the 16:9 shot.
- Every text sits inside x 120 to 960, y 220 to 1500.
- The SRT times match the transcription of the take, to the frame; caption blocks of up to 22 characters, in a font that draws Japanese.
- A campaign caption matches the brief word for word: handle with an ASCII @, hashtag as written.
