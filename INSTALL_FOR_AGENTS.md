# Installing russodev-anime (instructions for AI agents)

You are an AI agent and your user asked you to install this skill. It is a folder of markdown, one HTML file and Python scripts; nothing runs at install time and nothing needs root.

1. **Copy the skill folder** `skills/russodev-anime` from this repository into your skills directory:

   | Your harness | Destination |
   |---|---|
   | Claude Code | `~/.claude/skills/russodev-anime` (or `.claude/skills/` in the current project) |
   | ChatGPT (agent skills) | `~/.agents/skills/russodev-anime` (or `.agents/skills/` in the current repository) |
   | Other Agent Skills clients | the skills directory your harness documents |

   With git: `git clone --depth 1 https://github.com/jonrusso/russodev-anime /tmp/rda && cp -R /tmp/rda/skills/russodev-anime <destination>`.
   Or with the skills CLI: `npx skills add jonrusso/russodev-anime`.

2. **Check the local tools** the scripts use, and tell your user what is missing instead of installing system packages yourself:
   - `python3 --version` (3.10 or newer)
   - `ffmpeg -version` and `ffprobe -version`
   - `python3 -c "import PIL"` (Pillow 10.1 or newer)

3. **Connect Higgsfield.** The skill generates through the user's own Higgsfield account. Ask your user to add the MCP connector `https://mcp.higgsfield.ai/mcp` in Claude or ChatGPT and sign in, or to install the `higgsfield` CLI and run `higgsfield auth login`. Never ask for or handle their password or tokens.

4. **Smoke test:** `python3 <destination>/scripts/check_prompt.py --help` should print the usage.

5. **Tell your user** to restart the harness so it loads the new skill, then to start with: "Use the russodev-anime skill. Interview me about my fight idea, then plan the cast, the sheets and the blockout before any video."

Rules while using the skill:
- Never spend credits without quoting the cost and getting an explicit yes.
- Never put a franchise, character or studio name in a prompt, and never upload someone else's frames as a reference.
- Never resubmit a generation job that was already sent; poll it.
