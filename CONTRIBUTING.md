# Contributing

Issues and pull requests are welcome, failures included: a take that went wrong with its prompt teaches as much as one that worked.

- Keep `SKILL.md` under 500 lines; put detail in `references/`.
- Prompts describe technique only. `python3 skills/russodev-anime/scripts/check_prompt.py <file>` must pass on every prompt you add.
- If you test Route B (Anime Studio video), send the prompt, the parameters, the credits and what happened: it is the part of this skill we have tested least (one artifact test, no film).
- No large media, no personal paths, no media or job ids from your account, no credentials. Example images must be yours and under about 500 KB.
- Run `python3 -m pytest -q tests` before opening a pull request.
