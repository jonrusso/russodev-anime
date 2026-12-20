# 00. Setup and routes

Three ways to reach Higgsfield. Use one; they share the same account and credits.

## 1. MCP connector (what we used)

The connector puts Higgsfield's tools inside the chat, so the agent can quote, generate, wait and read results without leaving the conversation.

- **Claude:** add a custom connector named Higgsfield with the URL `https://mcp.higgsfield.ai/mcp`, then Connect and sign in. Higgsfield's own walkthrough is in their [ITOKIRI guide](https://higgsfield.ai/guides/itokiri-anime).
- **ChatGPT:** add the same URL as a connector. The [Anime Studio page](https://higgsfield.ai/anime-studio) has "Try in Claude" and "Try in ChatGPT" buttons that open the setup.
- **Load the official framework first:** send `/anime-studio` (or ask the agent to call `get_preset_instructions` with `/anime-studio`). It returns Higgsfield's current rules for Anime Cast, locations, props and video, plus the styles table. Read it at the start of every project: it changes.

Connector tools this skill uses:

| Tool | For |
|---|---|
| `get_preset_instructions` | load `/anime-studio` and its sub-references (cast, video, direction, weight, sequence, finishing, styles) |
| `generate_image` / `generate_image_batch` | Anime Cast and location sheets (`animation_studio_image`, `animation_studio_location`) |
| `estimate_video_cost` | the price before any video |
| `generate_video` / `generate_video_batch` | drafts, finals, parallel scenes |
| `transactions` | what was actually charged, job by job |

## 2. Higgsfield CLI

Good for scripts, batch jobs and checking prices from a terminal. Install it from the [official repository](https://github.com/higgsfield-ai/cli), then sign in once:

```bash
higgsfield auth login
higgsfield account status
higgsfield model get kling_4_5_preview
```

Checked on 19/12/2026 with CLI 1.2.3. `model get kling_4_5_preview` lists these parameters: `prompt`, `prompt_mode` (director or precision), `image_references`, `start_image`, `end_image`, `duration`, `aspect_ratio`, `resolution` (480p or 1080p), `draft`, `draft_job_id`, `draft_upscale_model`, `batch_size`, `folder_id`.

Quotes are free and create nothing. These came back that day:

```bash
higgsfield generate cost kling_4_5_preview --prompt "..." --duration 6 --resolution 480p --draft true    # 6 credits
higgsfield generate cost kling_4_5_preview --prompt "..." --duration 7 --resolution 480p --draft true    # 7 credits
higgsfield generate cost kling_4_5_preview --draft_job_id <draft_id> --resolution 1080p                # 17.5 for a 6 s draft, 20 for a 7 s draft
higgsfield generate cost kling_4_5_preview --prompt "..." --duration 7 --resolution 1080p                # 17.5 straight to 1080p, no draft
```

A generation, once the quote is approved (not run in our film, which used the connector; the flags come from `model get`):

```bash
higgsfield generate create kling_4_5_preview \
  --prompt "$(cat act1_v02.txt)" --prompt_mode director \
  --image-references ./sheets/vera.png --image-references ./sheets/nina.png \
  --image-references ./sheets/gym.png --image-references ./blockout/act1_a.png \
  --image-references ./blockout/act1_b.png --image-references ./blockout/act1_c.png \
  --duration 6 --resolution 480p --draft true --aspect_ratio 16:9 --wait --json
```

Local paths are uploaded automatically. Keep the order of `--image-references` equal to the `<<<image_N>>>` numbers in the prompt.

Not in the CLI: `higgsfield model list` (CLI 1.2.3) shows no `animation_studio_*` model. Route B runs through the MCP connector. A newer CLI may add it: check `model list` before you plan.

## 3. Official Higgsfield skills

`npx skills add higgsfield-ai/skills` installs Higgsfield's own skills for Claude Code, ChatGPT, Cursor and others ([repository](https://github.com/higgsfield-ai/skills)). They cover general image, video, audio and brand work through the CLI. On 19/12/2026 (version 0.14.0) none of them is about anime; this skill fills that gap and works alongside them.

## The two routes at step 5

| | Route A | Route B |
|---|---|---|
| Model | `kling_4_5_preview` | `animation_studio_video` |
| Reach | connector, site, CLI | connector (site: Anime Builder) |
| Duration we know works | 6 and 7 s per call | 3 to 45 s per call (documented) |
| Draft | 480p, `draft: true`, then finalize with `draft_job_id` | 480p draft by default, then finalize with `draft_job_id` |
| References | `image_references`, tagged `<<<image_1>>>` in order | up to 10 images tagged `@image1`, or a `start_image` (and optional `end_image`), never both kinds at once |
| Style | written in the prompt | built-in style id, palette, tempo, direction, fps |
| Speech | written in the prompt | `language: ja` (default) or `en`, `sound` on or off |
| Prompt limit | not documented; ours were 1,850 to 2,090 characters | 5,000 characters, keep under about 4,600 |
| Tested by us | yes, a finished film | no |

Both run on Kling 4.5: Anime Studio renders its clips with Kling 4.5 and adds its own prompt writing, style preset, held drawings (`fps`), a redraw of non-anime first frames and a reference sheet on top. In the director's test, its own prompt, the `fps` and the redraw of a non-anime first frame cleaned up the 480p artifacts ([05b](05b-anime-studio-video.md)). Both routes start from the same sheets, blockout and brief. You can also mix them: a long establishing scene in Route B, the hits in Route A, as long as the sheets and the brief are the same.
