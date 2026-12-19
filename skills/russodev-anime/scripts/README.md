# Scripts

Local and free. They never call a generator and never touch your account.

| Script | Needs | What it does |
|---|---|---|
| `check_prompt.py` | Python 3.10+ | Gate for a Route A (`<<<image_N>>>`) or Route B (`@imageN`) prompt: image tags numbered from 1 with no gaps and within the attached count, time ranges from 0 to the duration with no gap or overlap, spoken lines in Japanese script, "no subtitles" present, no franchise or studio names, a dolly zoom warning, an impact flash warning, the identity line, the length. `--names-only` checks a brief. |
| `drafts_sheet.py` | ffmpeg, ffprobe, Pillow | One labelled row per draft, frames sampled evenly, for side-by-side choice. |
| `same_take.py` | ffmpeg, ffprobe | PSNR between a draft and its 1080p final after scaling both down. On our files: same take 32 to 34 dB, different drafts of the same prompt 14 to 15 dB, gate at 25 dB. |
| `compare_sequences.py` | Python 3.10+ | Compares two Final Cut Pro 7 XML exports clip by clip. On our files it caught the round-trip error: one audio clip's in point moved from frame 15 to 19 and its crossfade disappeared. |

```bash
pip install -r requirements.txt
python3 check_prompt.py act1.txt --route kling --refs 6 --duration 6
python3 drafts_sheet.py drafts/act1_*.mp4 -o act1_drafts.jpg
python3 same_take.py drafts/act1_B.mp4 finals/act1_B_1080p.mp4
python3 compare_sequences.py approved.xml swapped.xml
```

All four print a plain verdict and accept `--json`. Exit code 0 means the gate passed.
