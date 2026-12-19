#!/usr/bin/env python3
"""Contact sheet of N drafts: one labelled row per draft, frames sampled evenly.

Usage:
  drafts_sheet.py act1_A.mp4 act1_B.mp4 act1_C.mp4 act1_D.mp4 act1_E.mp4 -o act1_drafts.jpg
  drafts_sheet.py drafts/*.mp4 -o sheet.jpg --frames 8 --labels A,B,C,D,E

Needs ffmpeg and ffprobe on PATH and Pillow.
"""
from __future__ import annotations

import argparse
import io
import json
import string
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


def duration(path: Path) -> float:
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", str(path)],
                         capture_output=True, text=True, check=True).stdout
    return float(json.loads(out)["format"]["duration"])


def grab(path: Path, t: float, width: int) -> Image.Image:
    png = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", str(path), "-frames:v", "1",
                          "-vf", f"scale={width}:-2", "-f", "image2pipe", "-vcodec", "png", "-"],
                         capture_output=True, check=True).stdout
    return Image.open(io.BytesIO(png)).convert("RGB")


def font(size: int):
    try:
        return ImageFont.load_default(size=size)
    except TypeError:  # Pillow older than 10.1
        return ImageFont.load_default()


def build(videos: list[Path], out: Path, frames: int = 6, frame_width: int = 320,
          labels: list[str] | None = None) -> Path:
    labels = labels or list(string.ascii_uppercase[: len(videos)])
    if len(labels) != len(videos):
        raise ValueError("one label per video")
    label_w, pad = 150, 6
    rows = []
    for v in videos:
        d = duration(v)
        times = [(i + 0.5) / frames * d for i in range(frames)]
        rows.append((v, d, [(t, grab(v, t, frame_width)) for t in times]))
    fh = max(img.height for _, _, fr in rows for _, img in fr)
    sheet = Image.new("RGB", (label_w + frames * (frame_width + pad) + pad, len(rows) * (fh + pad) + pad), "#111")
    draw = ImageDraw.Draw(sheet)
    big, small = font(44), font(13)
    for r, ((v, d, fr), lab) in enumerate(zip(rows, labels)):
        y = pad + r * (fh + pad)
        draw.text((14, y + 8), lab, fill="#a6e22e", font=big)
        draw.text((14, y + fh - 40), v.name[:22], fill="#ddd", font=small)
        draw.text((14, y + fh - 22), f"{d:.2f} s", fill="#999", font=small)
        for c, (t, img) in enumerate(fr):
            x = label_w + pad + c * (frame_width + pad)
            sheet.paste(img, (x, y))
            draw.text((x + 6, y + 4), f"{t:.1f}s", fill="#fff", font=small, stroke_width=2, stroke_fill="#000")
    out.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out, quality=88)
    return out


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    p.add_argument("videos", nargs="+", type=Path)
    p.add_argument("-o", "--out", type=Path, required=True)
    p.add_argument("--frames", type=int, default=6)
    p.add_argument("--width", type=int, default=320, help="width of each frame in pixels")
    p.add_argument("--labels", help="comma separated, one per video (default A, B, C...)")
    a = p.parse_args(argv)
    labels = a.labels.split(",") if a.labels else None
    out = build(a.videos, a.out, a.frames, a.width, labels)
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
