# VERA vs NINA: the prompts that made the film

Every prompt below was sent on 19/12/2026 exactly as written. Media ids are replaced by names in angle brackets. Takes marked **in the cut** are in the finished film; the others are here because they show a fix.

Reference order is part of the prompt: `<<<image_1>>>` is the first image in the request, `<<<image_2>>>` the second, and so on.

## 1. Style test (Anime Studio, two styles, same prompt)

```json
{
  "model": "animation_studio_image",
  "style": {"source": "higgsfield", "id": "crisp_pop"},
  "resolution": "2k",
  "use_case": "characters",
  "character": {
    "gender": "female", "age": 19, "build": "athletic",
    "face": {"eye_shape": "sharp", "eye_color": "dark brown with lime ring catchlight"},
    "hair": {"color": "black", "second_color": "lime green", "length": "chin"}
  }
}
```

The second request is the same with `"id": "modern_tv"`, which was chosen. Prompt (VERA):

```text
VERA, 19-year-old Brazilian street fighter, original character. Blunt black chin-length bob with a lime-green under-layer that flashes when she moves, narrowed sharp eyes with bright lime ring catchlights, wide toothy feral grin. Cropped black sleeveless fight top with lime piping, loose black cargo shorts, white tape wrapped around both shins, black high-top sneakers. Fixed detail: chunky lime fingerless MMA gloves on both hands. Lean athletic adult build, small head on broad shoulders. Drawing: crisp thick-to-thin black ink contours with a thin white outer keyline, flat saturated cel fills with hard two-tone shadows, glossy hard-edged highlight bands on the hair, bright irises with ring catchlight, high-key near-white background. Sheet: front, side and back turnaround, one high-angle pose thrusting a gloved fist at the lens in extreme foreshortening, three head expressions (toothy grin, narrowed glare, battle shout). No text, no logos.
```

## 2. Sheets in Modern TV

NINA, `animation_studio_image`, `use_case: characters`, `character: {gender: female, age: 17, build: slim, face: {eye_shape: almond, eye_color: "dark brown with violet ring catchlight"}, hair: {color: black, second_color: "violet gloss", length: shoulder}}`:

```text
NINA, 17-year-old Brazilian fighter, original character. Round thin gold wire-rimmed glasses that never fall off, light freckles across nose and cheeks, black hair in a low ponytail with violet gloss highlights, calm half-lidded stare with bright violet ring catchlights, a tiny confident smirk. Oversized sky-grey training jacket with two orange stripes on the sleeves, black shorts over black tights, white high-top sneakers, black fingerless gloves. Slim fast build, adult proportions, small head on shoulders. Drawing: crisp thick-to-thin black ink contours with a thin white outer keyline, flat saturated cel fills with hard two-tone shadows, glossy hard-edged highlight bands on the hair, high-key near-white background. Sheet: front, side and back turnaround, one low crouch ready to spring, three head expressions (calm stare, narrowed focus, sharp exhale). No text, no logos.
```

Rooftop gym, `animation_studio_location`, `use_case: places`:

```text
Empty abandoned rooftop gymnasium on top of a São Paulo tower, original location. A tall square hall about 20 meters wide and 12 meters high. Floor of small white and pale grey square tiles with long rectangles of hard sunlight from four square skylights in the ceiling. Muted violet wooden wall panels with tall narrow windows, a pair of old gymnastic rings hanging on long ropes from the ceiling, chalk dust drifting in the light beams, one cracked tile near the center. Seen from a high corner looking down with steep three-point perspective so the floor converges. Crisp thick-to-thin black ink lines, flat cel shading with hard two-tone shadows, high-key bright light. No people, no text.
```

City rooftops, `animation_studio_location`, `use_case: places` (it came back at eye level, not fisheye):

```text
Dense São Paulo skyline seen from high above in midday sun, original location. Hundreds of pale concrete apartment towers with flat rooftops, rusted cylindrical water tanks, antennas and laundry lines, one tower roof in the foreground with a grey water tank on stilts and a low ledge. Deep blue sky with a few bright white clouds at the edges. Extreme high-angle fisheye perspective, the city curving toward the horizon so the streets converge to a vanishing point below. Crisp thick-to-thin black ink lines, flat cel shading with hard two-tone shadows, hatched shadow sides on buildings, high-key bright light. No people, no text, no readable signs.
```

## 3. Act 1, round v02 (draft B **in the cut**)

Kling 4.5 Preview, References, `prompt_mode: director`, 6 s, 480p, `draft: true`, 16:9. References: `<sheet_VERA>`, `<sheet_NINA>`, `<location_gym>`, `<guide_act1_a>`, `<guide_act1_b>`, `<guide_act1_c>`.

```text
6-second Japanese TV anime fight, top-tier studio sakuga key animation, original characters.
VERA (<<<image_1>>>), 19, black bob with lime under-layer, lime fingerless MMA gloves, feral toothy grin.
NINA (<<<image_2>>>), 17, round gold wire glasses that never fall, sky-grey track jacket with orange stripes, calm half-lidded stare.
Place: the abandoned rooftop gym of <<<image_3>>>: white tiles, four skylights, two hanging gym rings.
Camera follows the grey blockout guides <<<image_4>>>, <<<image_5>>>, <<<image_6>>> in order: copy only their camera angle, lens and framing; the grey mannequins are placeholders, never draw them. The camera never settles, entering and leaving every shot in motion.
0-2s: upside-down camera glued to the ceiling, 15mm; VERA hangs one beat from a gym ring, shouts, lets go and drops past the lens, lime fist huge in foreshortening, ropes whip past the lens.
2-4s: camera orbits them in mid-air with a half roll; a held anticipation pose, then three hits snap on ones, each with a smear frame, a one-frame inverted black-and-white impact flash and a screen shake; hair and jacket follow through after each hit.
4-6s: camera skims low over the tiles through chalk dust, looking up; NINA pushes her glasses up with one finger, says her line, and her heel snaps up and launches VERA into a skylight; glass bursts into hard-edged cel shards and white light.
Style: Japanese TV anime key animation, held key poses then fast snaps, thick-to-thin ink lines with thin white keyline, flat cel color with hard two-tone shadows, glossy hair bands, painted background with atmospheric depth, speed lines, debris as cel chunks with drop shadows.
Audio: wind, whoosh, three sharp punch cracks, tile crunch, glass burst. Spoken Japanese only: VERA shouts "行くぞ！" as she lets go; NINA, quiet and cool, says "甘い。" before the kick.
Keep both faces, outfits and colors identical to <<<image_1>>> and <<<image_2>>> in every frame; no text, no logos, no watermark, no subtitles.
```

## 4. Act 2, round v02 (draft D **in the cut**, frames 107 to 144)

Same parameters, 7 s. References: `<sheet_VERA>`, `<sheet_NINA>`, `<location_rooftops>`, `<guide_act2_a>`, `<guide_act2_b>`, `<guide_act2_c>`. This round still asked for a dolly zoom; the buildings bent (see the traps).

```text
7-second Japanese TV anime fight, top-tier studio sakuga key animation, original characters.
VERA (<<<image_1>>>), 19, black bob with lime under-layer, lime fingerless MMA gloves, feral toothy grin.
NINA (<<<image_2>>>), 17, round gold wire glasses that never fall, sky-grey track jacket with orange stripes, calm half-lidded stare.
Place: high above the city rooftops of <<<image_3>>>: a rusty rooftop water tank, antennas, a sea of clouds lit by a low sun.
Camera follows the grey blockout guides <<<image_4>>>, <<<image_5>>>, <<<image_6>>> in order: copy only their camera angle, lens and framing; the grey mannequins are placeholders, never draw them. The camera never settles, entering and leaving every shot in motion.
0-2s: VERA bursts up out of a skylight into open sky and both fall; camera spirals around them, 24mm, clouds tearing past the lens, hair and jackets whipping in the wind.
2-5s: camera drops under them looking straight up into the sun, 14mm; they trade blows in freefall, silhouettes rim-lit, a held pose then a punch snapping on ones with a one-frame inverted black-and-white impact flash; VERA laughs and says her line.
5-7s: NINA lands crouched on the water tank roof; dolly-zoom vertigo on her face, the city stretching behind; then a whip pan with streaked speed lines toward VERA diving in.
Style: Japanese TV anime key animation, held key poses then fast snaps, smear frames, thick-to-thin ink lines with thin white keyline, flat cel color with hard two-tone shadows, glossy hair bands, painted sky and clouds with atmospheric depth, sun flare, wind lines.
Audio: roaring wind, cloth flapping, punch crack, metal tank boom, whip-pan whoosh. Spoken Japanese only: VERA, laughing in freefall, says "楽しくなってきた！".
Keep both faces, outfits and colors identical to <<<image_1>>> and <<<image_2>>> in every frame; no text, no logos, no watermark, no subtitles.
```

## 5. Act 2, round v03 (drafts A and B **in the cut**)

Same references. The dolly zoom became a rigid multiplane.

```text
7-second Japanese TV anime fight, top-tier studio sakuga key animation, original characters.
VERA (<<<image_1>>>), 19, black bob with lime under-layer, lime fingerless MMA gloves, feral toothy grin.
NINA (<<<image_2>>>), 17, round gold wire glasses that never fall, sky-grey track jacket with orange stripes, calm half-lidded stare.
Place: high above the city rooftops of <<<image_3>>>: a rusty rooftop water tank, a sea of clouds lit by a low sun.
Camera follows the grey blockout guides <<<image_4>>>, <<<image_5>>>, <<<image_6>>> in order: copy only their camera angle and framing; the grey mannequins are placeholders, never draw them. The camera never settles.
0-2s: VERA bursts up out of a skylight into open sky and both fall; camera spirals around them, clouds tearing past the lens, hair and jackets whipping in the wind.
2-5s: camera drops under them looking straight up into the sun; they trade blows in freefall, silhouettes rim-lit, a held pose then a punch snapping on ones with a one-frame inverted black-and-white impact flash; VERA laughs and says her line.
5-7s: NINA lands crouched on the water tank roof; anime multiplane vertigo: NINA stays the same size on screen while the flat painted city background behind her slowly scales up as one rigid layer, every building straight and rigid, no lens distortion, no warping, no wobble; then a whip pan with streaked speed lines toward VERA diving in.
Style: Japanese TV anime key animation, held key poses then fast snaps, smear frames, thick-to-thin ink lines with thin white keyline, flat cel color with hard two-tone shadows, glossy hair bands, painted sky and city with straight architectural lines, sun flare, wind lines.
Audio: roaring wind, cloth flapping, punch crack, metal tank boom, whip-pan whoosh. Spoken Japanese only: VERA, laughing in freefall, says "楽しくなってきた！".
Keep both faces, outfits and colors identical to <<<image_1>>> and <<<image_2>>> in every frame; no text, no logos, no watermark, no subtitles.
```

## 6. Act 3, round v04, synthesis (draft A **in the cut**)

Eight references: `<sheet_VERA>`, `<sheet_NINA>`, `<face_crop_1>`, `<face_crop_2>` (from the draft with the best drawing), `<location_rooftops>`, `<impact_frame_1>`, `<impact_frame_2>`, `<impact_frame_3>` (from the draft with the best impacts). Each one's role is named in the prompt.

```text
7-second Japanese TV anime fight, top-tier studio sakuga key animation, original characters.
VERA (<<<image_1>>>), 19, black bob with lime under-layer, lime fingerless MMA gloves, feral toothy grin.
NINA (<<<image_2>>>), 17, thin round gold wire glasses always on, sky-grey track jacket with orange stripes, calm half-lidded stare.
Character drawing: faces, eyes, hair shapes, line weight and cel shading exactly as in <<<image_3>>> and <<<image_4>>> in every close-up.
Place: the city rooftops of <<<image_5>>>: a glass gym box, two concrete ledges, wide blue sky.
Action and impact effects follow <<<image_6>>>, <<<image_7>>>, <<<image_8>>> in order: copy their camera angles, impact framing and effects.
0-2s: camera rolled sideways over the city, radial speed-line crash zoom (<<<image_6>>>) into an extreme close-up where VERA's lime fist meets NINA's white sneaker sole head-on and holds one beat (<<<image_7>>>); snap to their two faces pressed close in the clash, VERA grinning through her teeth, NINA calm (<<<image_3>>>); one-frame inverted black-and-white impact flash.
2-4.5s: high aerial over the glass gym box (<<<image_8>>>): the whole box bursts outward, huge hard-edged glass shards and dust rings blasting across the rooftop, both thrown apart as small silhouettes, glass raining.
4.5-7s: they land on two separate ledges, then a close two-shot (<<<image_4>>>), panting, hair settling, the painted city behind them steady and rigid; VERA wipes her lip with her glove and grins, NINA pushes her glasses up.
Style: Japanese TV anime key animation, held key poses then fast snaps on ones, smear frames, thick-to-thin ink lines, flat cel color with hard two-tone shadows, glossy hair bands, painted background art with straight rigid buildings, speed lines.
Audio: impact boom, glass explosion, shockwave rumble, glass rain, then wind and heavy breathing. Spoken Japanese only: VERA, out of breath and grinning, says "まだ終わってないよ。".
Keep both faces, outfits and colors identical to <<<image_1>>> and <<<image_2>>> in every frame; no text, no logos, no watermark, no subtitles.
```

## 7. Act 3, round v05, the SPACE RULE (not in the cut)

Written after a take showed the fighters outside the glass box and then inside it. The edit kept the v04 take, but the rule is the fix to reuse.

```text
7-second Japanese TV anime fight, top-tier studio sakuga key animation, original characters.
VERA (<<<image_1>>>), 19, black bob with lime under-layer, lime fingerless MMA gloves, feral toothy grin.
NINA (<<<image_2>>>), 17, thin round gold wire glasses always on, sky-grey track jacket with orange stripes, calm half-lidded stare.
Draw both faces exactly as in <<<image_3>>> and <<<image_4>>>.
Place: a small square glass greenhouse box on a city rooftop (<<<image_6>>>, <<<image_8>>>), blue midday sky.
SPACE RULE: the fight happens INSIDE the glass box. NINA is already standing inside it. Every close shot until the burst shows glass walls and their reflections right behind both girls. Nobody is outside the box until it explodes.
0-2s: VERA dives from the sky and crashes down through the glass roof into the box; inside, her lime fist meets NINA's raised sneaker sole, held one beat, faces close like <<<image_5>>> and <<<image_3>>>, glass walls around them; one-frame inverted black-and-white impact flash.
2-4.5s: top-down aerial of the same box (<<<image_6>>>): the shockwave bursts the box from inside outward, ring shockwave and hard-edged glass shards (<<<image_7>>>), both girls are thrown out of it in opposite directions.
4.5-7s: both land crouched on the rooftop ledges outside the broken box, close two-shot against the city; VERA wipes her lip with her glove, NINA pushes her glasses up.
Style: Japanese TV anime key animation, held key poses then fast snaps, smear frames, thick-to-thin ink lines, flat cel color with hard two-tone shadows, painted background, straight rigid buildings.
Audio: glass crash, punch crack, shockwave boom, shard rain, heavy breathing. Spoken Japanese only: VERA, out of breath, grinning, says "まだ終わってないよ。".
Each character keeps exactly the same look in every shot. Hard cuts between shots. No text, no logos, no watermark, no subtitles.
```

## 8. Finalize a picked draft to 1080p

Only these fields. Adding `duration` or `aspect_ratio` returned a 422.

```json
{"model": "kling_4_5_preview", "draft_job_id": "<picked draft job id>", "resolution": "1080p"}
```
