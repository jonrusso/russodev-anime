# 05a. Route A: Kling 4.5 Preview drafts and finals

![Five drafts of act 1 side by side](../../../docs/images/act1-five-drafts.jpg)

## What to do

1. **Order the references** and keep that order for the whole act:

   | Tag | Image |
   |---|---|
   | `<<<image_1>>>` | character A sheet |
   | `<<<image_2>>>` | character B sheet |
   | `<<<image_3>>>` | location sheet |
   | `<<<image_4>>>` to `<<<image_6>>>` | blockout guide frames, start, middle, end |

   In a synthesis round you may add face crops and frames from earlier drafts. Name each one's role in the prompt ("Character drawing ... as in <<<image_3>>>", "Action and impact effects follow <<<image_6>>>"). The most we sent was 9.
2. **Write the prompt** with the skeleton below. Every time range is written, the ranges cover the whole duration, and the last line locks identity and bans text.
3. **Check it:** `python3 scripts/check_prompt.py act1.txt --route kling --refs 6 --duration 6`.
4. **Quote, then ask.** `estimate_video_cost` in the connector or `higgsfield generate cost`. A 480p draft cost 1 credit per second.
5. **Send five drafts of the same prompt.** `count` goes up to 4 per call, so five drafts are one call of 1 and one of 4 (or 4 plus 1).
6. **Build the contact sheet** with `scripts/drafts_sheet.py` and compare A to E. Note which draft has the best drawing, the best hits, the best light, the best space. They are rarely the same draft.
7. **Next round, if needed:** keep what worked, fix only what failed, and say it by role. Our act 2 synthesis used "C fights, D light, A consistency"; act 3 used "D drawings with A impacts".
8. **Do not finalize yet.** 1080p comes after the edit picks the takes (step 8).

## What the drafts are

- 848 x 480, 24 fps, with the model's own audio (voices and effects).
- Not the exact length you asked for. Measured: 6.17 to 6.46 s for a 6 s request, 6.79 to 7.67 s for 7 s. Plan the edit on the file, not on the request.
- Softer than the final. We finalized one act 1 draft early to check: the 1080p re-renders line and detail sharp, and the 480p blur and blocks were compression, not drawing. Judge drawing, faces, hands, space and camera on the 480p; do not reject a draft for softness.

## The rounds of VERA vs NINA

| Round | What changed | Drafts | Outcome |
|---|---|---|---|
| v01 | act 1 only, the first prompt | 5 (1 + 4) | D read as the most "top tier" (black-and-white impact frames, extreme angles), B as the most faithful to the blockout; an English "Gotcha!" was rejected |
| v02 | all three acts, Japanese lines, studio technique written out (held key poses, hits on ones, one-frame inverted impact, smears, debris as cel chunks, a pause before the hit) | 12 | act 1 draft B and act 2 draft D made the final cut; the act 2 and 3 dolly zooms bent the city |
| v03 | acts 2 and 3, rigid multiplane instead of dolly zoom | 8 | act 2 drafts A and B made the cut |
| v04 | synthesis by role (below) | 8 | act 3 draft A made the cut |
| v05 | act 3 with the SPACE RULE (inside the glass box until it bursts) | 4 | continuity fixed; the edit still preferred v04 A |

**Synthesis, act 3.** The director: "Aqui, no ato 3, eu gostei muito do A e do D. O D tem cenas que mostram o rosto, mas o A tem cenas de impacto melhor." The faces and drawing of D (the close clash at 1.75 s and the last shot at 6.5 s) went in as line anchors; the crash zoom, fist against sneaker and box explosion of A went in as action and effect guides. Nothing was edited over either draft.

**Synthesis, act 2.** "No ato 2, as movimentações de luta no C ficaram muito boas. A D foi a melhor iluminação, e a [A] foi a melhor consistência de shot. O B não ficou bom." The hits of C, the light of D and the framing and continuity of A went in as references; B was dropped.

Parameters we sent (connector):

```json
{
  "model": "kling_4_5_preview",
  "prompt_mode": "director",
  "count": 4,
  "duration": 7,
  "resolution": "480p",
  "draft": true,
  "aspect_ratio": "16:9",
  "medias": [
    {"value": "<sheet_A>", "role": "image_references"},
    {"value": "<sheet_B>", "role": "image_references"},
    {"value": "<location>", "role": "image_references"},
    {"value": "<guide_a>", "role": "image_references"},
    {"value": "<guide_b>", "role": "image_references"},
    {"value": "<guide_c>", "role": "image_references"}
  ],
  "prompt": "..."
}
```

## Prompt skeleton

```text
<D>-second Japanese TV anime fight, top-tier studio sakuga key animation, original characters.
<A> (<<<image_1>>>), <age>, <hair>, <fixed detail>, <expression>.
<B> (<<<image_2>>>), <age>, <fixed detail>, <clothes>, <expression>.
Place: <location> of <<<image_3>>>: <the objects the action touches>.
Camera follows the grey blockout guides <<<image_4>>>, <<<image_5>>>, <<<image_6>>> in order:
copy only their camera angle, lens and framing; the grey mannequins are placeholders, never
draw them. The camera never settles, entering and leaving every shot in motion.
SPACE RULE: <where each character is until what event>.
0-2s: <camera move and lens>; <action>; <one hit, held pose then snap>.
2-4s: <camera>; <action>; <the decisive hit: one-frame inverted black-and-white impact flash>.
4-6s: <camera>; <landing or exit>; <the line is said here>.
Style: Japanese TV anime key animation, held key poses then fast snaps on ones, smear frames,
thick-to-thin ink lines, flat cel color with hard two-tone shadows, glossy hair bands, painted
background with straight rigid buildings, speed lines, debris as hard-edged cel chunks.
Audio: <four or five sounds in order>. Spoken Japanese only: <A>, <feeling>, says "<line>".
Keep both faces, outfits and colors identical to <<<image_1>>> and <<<image_2>>> in every
frame; no text, no logos, no watermark, no subtitles.
```

Full prompts that made the film: [vera-nina-prompts.md](../assets/examples/vera-nina-prompts.md).

## Finals at 1080p

![The same take at 480p and 1080p](../../../docs/images/draft-480p-vs-final-1080p.jpg)

Finalize a draft through its own job. Send only these fields:

```json
{"model": "kling_4_5_preview", "draft_job_id": "<draft job id>", "resolution": "1080p"}
```

Adding `duration` or `aspect_ratio` returned a 422: "Kling 4.5 Preview finalization uses the original draft parameters". The 1080p files came out 1888 x 1072. The final is the same take as the draft, redrawn sharper; `scripts/same_take.py` proves it before the media swap.

Price on 19/12/2026: 17.5 credits for a 6 s draft and 20 for a 7 s draft, confirmed by quote and by the transactions list. Going straight to 1080p without a draft quoted 15 (6 s) and 17.5 (7 s), so a draft plus its final costs more per take than a blind 1080p. The draft pays for itself because you see five options for the price of one 1080p.

## Gate

- `check_prompt.py` passes with no errors; warnings were read and either fixed or accepted on purpose.
- The quote was shown and approved before sending. Job ids are in the manifest.
- The contact sheet exists and each draft has a one-line verdict.
- Nothing is finalized until the edit has picked it.
