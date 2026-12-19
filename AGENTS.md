# Working on this repository (for AI agents and contributors)

This repository publishes one Agent Skill, `skills/russodev-anime`, for Claude Code, ChatGPT and other Agent Skills clients.

## Layout
- `skills/russodev-anime/SKILL.md`: the two routes, the nine steps and the rules. Keep it under 500 lines; detail goes in `references/`.
- `references/`: one file per step, loaded on demand. `05a` is the tested Kling route, `05b` the official Anime Studio route.
- `scripts/`: local, free Python tools. Standard library plus Pillow; ffmpeg for the video checks.
- `assets/`: the VERA vs NINA prompts, templates and the Three.js blockout.
- `examples/vera-nina/`: the case study, with what worked and what failed.
- `.claude-plugin/` and `.agents/plugins/`: marketplace catalogs for Claude Code and ChatGPT.

## Rules
1. Frontmatter uses only spec fields: `name`, `description`, `license`, `compatibility`, `metadata`. The name matches the folder. The description stays under 1,024 characters.
2. Prompts describe technique. Never add a franchise, character, studio or artist name to a prompt template; `check_prompt.py` must pass on every published prompt.
3. Anything taken from Higgsfield's documentation is paraphrased and linked, never copied at length, and marked as not tested by us until it is.
4. No media ids, job ids of private accounts, personal paths, credentials or files over 5 MB. Example media must be ours and small.
5. Run `python3 -m pytest -q tests` before committing. CI also greps for personal paths.
6. Change the version in one place (`.claude-plugin/marketplace.json`), mirror it in `plugin.json` and the `SKILL.md` metadata, and add a CHANGELOG entry.
7. Write plainly: short sentences, no em dashes, numbers measured rather than guessed, dates on every price.
