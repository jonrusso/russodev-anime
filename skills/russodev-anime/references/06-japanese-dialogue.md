# 06. Japanese dialogue

## Why Japanese

Both video models generate the voices with the picture. In an anime, an English line breaks the spell: our first act 1 had VERA shout "Gotcha!" and it was rejected on sight ("esse gotcha da personagem nao fez muito sentido. Tem que ser em Japones"). Higgsfield's ITOKIRI team tried other languages first and found English delivery flat; Anime Studio defaults to `language: ja`.

## What to do

1. **One short line per act, tied to an action.** It is said while something happens: letting go of a ring, pushing glasses up, wiping a lip.
2. **Write the feeling next to the line.** "NINA, quiet and cool, says ...", "VERA, laughing in freefall, says ...". Without a feeling the model picks one, often flat.
3. **Write the line in Japanese script, in quotes,** after "Spoken Japanese only:". No romaji, no translation in the prompt.
4. **Ban subtitles in the prompt.** Subtitles go in the edit as SRT (step 9).
5. **Check what was said.** Generated speech can drift. Transcribe the audio of the chosen take (Whisper or any speech-to-text with Japanese) and time the line before you write the SRT.

## The lines in VERA vs NINA

| Act | Who, feeling | Line | Meaning | Action |
|---|---|---|---|---|
| 1 | VERA, shouting | 行くぞ！ | here I go | lets go of the gym ring |
| 1 | NINA, quiet and cool | 甘い。 | too soft | right before her kick |
| 2 | VERA, laughing in freefall | 楽しくなってきた！ | now it's getting fun | mid-air exchange |
| 3 | VERA, out of breath, grinning | まだ終わってないよ。 | it's not over yet | after the glass box bursts |

Transcription of the final act 3 take found まだ終わってないよ。 from 5.86 s to 7.12 s, which became the subtitle "まだ終わってないよ。 / Ainda não acabou." in the Reels cut.

## Prompt line

```text
Audio: <sounds in order>. Spoken Japanese only: <NAME>, <feeling>, says "<Japanese line>".
... no text, no logos, no watermark, no subtitles.
```

## Gate

- `check_prompt.py` finds no Latin letters inside quoted speech and finds "no subtitles".
- Every line has a speaker, a feeling and an action.
- The chosen take was transcribed and the line is where the SRT says it is.
