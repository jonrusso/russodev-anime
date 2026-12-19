#!/usr/bin/env python3
"""Confirm that a 1080p final is the same take as the 480p draft it came from.

Both videos are scaled to the same small size and compared frame by frame with
ffmpeg's PSNR filter. On VERA vs NINA files, draft and final of the same take
averaged 32 and 34 dB; two different drafts of the same prompt averaged 14 and 15 dB.

Usage:
  same_take.py draft_480p.mp4 final_1080p.mp4
  same_take.py draft.mp4 final.mp4 --threshold 25 --fps 4 --json

Exit code 0 for the same take, 1 otherwise. Needs ffmpeg and ffprobe on PATH.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path


def duration(path: Path) -> float:
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", str(path)],
                         capture_output=True, text=True, check=True).stdout
    return float(json.loads(out)["format"]["duration"])


def compare(a: Path, b: Path, fps: float = 4, width: int = 480, height: int = 270,
            threshold: float = 25.0) -> dict:
    with tempfile.TemporaryDirectory() as tmp:
        stats = Path(tmp) / "psnr.log"
        chain = f"fps={fps},scale={width}:{height}:flags=bicubic,format=yuv420p,setpts=PTS-STARTPTS"
        graph = f"[0:v]{chain}[a];[1:v]{chain}[b];[a][b]psnr=stats_file={stats.name}"
        run = subprocess.run(["ffmpeg", "-v", "info", "-nostats", "-i", str(a), "-i", str(b),
                              "-lavfi", graph, "-f", "null", "-"],
                             capture_output=True, text=True, cwd=tmp)
        if run.returncode != 0:
            raise RuntimeError(run.stderr[-800:])
        per_frame = []
        for line in stats.read_text().splitlines():
            m = re.search(r"psnr_avg:(inf|[\d.]+)", line)
            if m:
                per_frame.append(99.0 if m.group(1) == "inf" else float(m.group(1)))
    if not per_frame:
        raise RuntimeError("no frames compared")
    avg = sum(per_frame) / len(per_frame)
    da, db = duration(a), duration(b)
    return {
        "draft": str(a), "final": str(b),
        "frames_compared": len(per_frame),
        "psnr_avg_db": round(avg, 2), "psnr_min_db": round(min(per_frame), 2),
        "duration_draft_s": round(da, 3), "duration_final_s": round(db, 3),
        "duration_match": abs(da - db) <= 0.1,
        "threshold_db": threshold,
        "same_take": avg >= threshold,
    }


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    p.add_argument("draft", type=Path)
    p.add_argument("final", type=Path)
    p.add_argument("--threshold", type=float, default=25.0, help="average PSNR in dB for the same take")
    p.add_argument("--fps", type=float, default=4, help="frames per second to sample")
    p.add_argument("--json", action="store_true")
    a = p.parse_args(argv)
    r = compare(a.draft, a.final, a.fps, threshold=a.threshold)
    if a.json:
        print(json.dumps(r, indent=2))
    else:
        verdict = "SAME TAKE" if r["same_take"] else "DIFFERENT TAKE"
        print(f"{verdict}: PSNR average {r['psnr_avg_db']} dB, lowest frame {r['psnr_min_db']} dB, "
              f"{r['frames_compared']} frames; durations {r['duration_draft_s']} s and {r['duration_final_s']} s"
              + ("" if r["duration_match"] else " (they differ)"))
    return 0 if r["same_take"] else 1


if __name__ == "__main__":
    sys.exit(main())
