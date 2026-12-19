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

## Gate

- The 9:16 is the same drawing and the same duration as the 16:9 shot.
- Every text sits inside x 120 to 960, y 220 to 1500.
- The SRT times match the transcription of the take, to the frame.
