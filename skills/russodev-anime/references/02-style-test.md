# 02. Style test

![Crisp Pop and Modern TV side by side](../../../docs/images/style-test-crisp-pop-vs-modern-tv.jpg)

## What to do

Anime Studio's image model draws in a built-in style chosen by id. Before you make the cast, generate **one** character sheet in **two** styles with the same prompt and pick by eye.

1. Load `/anime-studio` and read its styles table. On 19/12/2026 it named Modern TV as the default for an open brief and pointed fight work to Shounen Action or Dark Sakuga. We compared Crisp Pop with Modern TV because both kept thin clean lines that survive motion.
2. Send both in one batch, same prompt, same `character` block, same `run_id`:

```json
{
  "model": "animation_studio_image",
  "style": {"source": "higgsfield", "id": "modern_tv"},
  "resolution": "2k",
  "use_case": "characters",
  "character": {
    "gender": "female", "age": 19, "build": "athletic",
    "face": {"eye_shape": "sharp", "eye_color": "dark brown with lime ring catchlight"},
    "hair": {"color": "black", "second_color": "lime green", "length": "chin"}
  },
  "prompt": "<the character prompt from step 1>"
}
```

   The second request is identical with `"id": "crisp_pop"`.
3. Show both side by side at the same size. Ask one question: which one do you want the whole film to look like?

## What happened in VERA vs NINA

Two sheets, 1.75 credits each. Modern TV won ("gosto dessa estetica para o anime"). Every later sheet used Modern TV.

## Gate

- Same prompt, two styles, one picked by the person who owns the film.
- The chosen style id is written in `plan.json` and the brief. No later sheet uses another one.
