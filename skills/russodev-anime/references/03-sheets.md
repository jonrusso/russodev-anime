# 03. Character and location sheets

![NINA sheet and the two locations](../../../docs/images/sheets-nina-and-locations.jpg)

## What to do

Our sheets came out of Higgsfield's [Anime Studio](https://higgsfield.ai/anime-studio?utm_id=vxaumh&utm_source=github&utm_medium=influencer&utm_campaign=029_anime_kling45&utm_content=russodev_029_anime_studio) (Anime Cast for the characters, Anime Locations for the places), and we recommend starting there. It holds the style fixed across every sheet, and its sheets are the references every take of the film used.

Make one sheet per character and one per place, all in the style picked in step 2. These are the fixed references every take will see.

**Characters** use `animation_studio_image` with `use_case: "characters"`, the `style` from step 2 and a `character` block (gender, age, build, face, hair). Higgsfield documents the sheet layout as fixed: two full-body views (front and back) and one three-quarter portrait, 16:9 at 2K. Asking for extra poses in the prompt may be ignored, so check what came back instead of assuming. Prompt limit: 3,000 characters. Up to 5 image references can steer it, each with a `reference_focus`.

**Places** use `animation_studio_location` with `use_case: "places"`. Describe size, floor, walls, light, two or three objects the action will touch (gym rings, a cracked tile, a water tank) and the camera height. Say "No people, no text."

**Props** (a sword, a cup) use `animation_studio_prop` when an object must stay identical across shots.

Send the cast and places of one film in one batch with the same `run_id`, so they share a project in Higgsfield.

## Prompt model (location)

```text
<Place>, original location. <Size and shape>. <Floor>, <light and where it comes from>.
<Walls and windows>, <two or three objects the action uses>, <atmosphere: dust, wind>.
Seen from <camera height and angle>. Crisp thick-to-thin black ink lines, flat cel shading
with hard two-tone shadows, high-key bright light. No people, no text, no readable signs.
```

## Lock the sheets

An approved sheet never changes. If a take needs something the sheet does not show, make a new sheet, approve it, and give it a new file name. Never paint over an approved sheet or a generated frame to fix a take.

## Faces: add a close-up when they drift

Higgsfield's ITOKIRI team saw their heroine's eyes grow large and round in the pilot. The cause was the reference: her face only appeared small, inside a full-body drawing. Two face close-ups added to every reference sheet fixed it. We met the same need in Route A: the synthesis round passed two face crops from the best drafts as extra references, labelled "Character drawing: faces, eyes, hair shapes, line weight and cel shading exactly as in <<<image_3>>> and <<<image_4>>>".

## What happened in VERA vs NINA

- Five sheets at 1.75 credits: VERA in two styles, then NINA, the gym and the rooftops in Modern TV.
- The rooftops prompt asked for an extreme high-angle fisheye; the sheet came back at eye level. We kept it, because the camera comes from the blockout, not from the location sheet.
- Approved with "pode liberar os 7 créditos do ato 1, gostei das fichas".

## Gate

- Every character and place the film needs has an approved sheet in the same style.
- Each sheet was checked at 100 %: fixed details present (gloves, glasses), right number of hands and fingers, no text.
- File names and Higgsfield ids are in the manifest. From here on, references are chosen from this list only.
