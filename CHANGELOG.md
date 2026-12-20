# Changelog

All notable changes to this project are documented here. Format: [Keep a Changelog](https://keepachangelog.com), versioning: SemVer.

## [0.1.4] - 2026-12-19
### Changed
- Route B, from the director's own test: three Anime Studio layers cleaned up the 480p artifacts of Kling 4.5 (the prompt the studio writes, the drawings a second and the redraw of a non-anime first frame). Style and palette were not among them. No claim that Anime Studio is an official artifact fixer; which artifacts he saw is not recorded, so the per-layer targets stay marked as our reading.

## [0.1.3] - 2026-12-19
### Added
- Step 4: cinema composition shot by shot (thirds, leading lines, three planes, 180-degree axis, look room), perspective (horizon, camera height, lens) and a shot composition sheet in `assets/templates/`. The blockout template draws a thirds grid and the horizon (key `g`), never in the exported frames.
- Route B: Anime Studio runs on Kling 4.5 (model card) and adds prompt writing, a style preset, held drawings (`fps`) and its own reference sheet; what each layer targets among the Kling 4.5 artifacts, with the director's own words.

### Fixed
- Claude Code plugin install: the marketplace entry set `strict: false` and `skills` next to a `plugin.json`, so Claude Code would not load the plugin (`claude plugin validate` failed). Both fields removed; install tested with `claude plugin marketplace add` and `claude plugin install`.

### Changed
- Only the ASCII @ in the repository; the full-width at sign is written as U+FF20, with a CI gate.

## [0.1.2] - 2026-12-19
### Changed
- Step 9: the vertical of a generated scene comes from the Higgsfield AI reframe or a new 9:16 generation with the same sheets and prompt, checked side by side with the original and shown to the owner. The two-halves cut and the band were an error in our project, not a method, and left the step-by-step.
- New rule 15: a paid generation is never thrown away before its owner sees it. Costs now count 77.5 credits as avoidable; the 99.75 reframe was the right tool, dropped unseen.

### Added
- Recommendation of Higgsfield's Anime Studio, where our sheets came from, in step 3 and in the README.

## [0.1.1] - 2026-12-19
### Added
- Step 4 now starts with camera references: anime drawings with more than three vanishing points (Pinterest) for the impact shots, read into lens, angle and horizon, kept as links and never uploaded or committed.

## [0.1.0] - 2026-12-19
### Added
- `russodev-anime` skill: nine steps from concept to Reels, made from VERA vs NINA (19.7 s, 5 takes, 533.5 credits, about two hours).
- Two routes at step 5: Kling 4.5 Preview References (tested) and Higgsfield Anime Studio video (official framework, documented, not yet tested by us).
- Setup for the Higgsfield MCP connector, the `higgsfield` CLI (prices checked with `generate cost`) and the official Higgsfield skills.
- Scripts: `check_prompt.py`, `drafts_sheet.py`, `same_take.py`, `compare_sequences.py`, with tests and CI.
- Three.js blockout template with speed matching at every cut and guide frame export.
- The VERA vs NINA prompts, a film plan, a brief and a job manifest template, and the case study.
