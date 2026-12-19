#!/usr/bin/env python3
"""Compare two Final Cut Pro 7 XML exports (xmeml) of an edit, clip by clip.

Use it after swapping 480p drafts for 1080p finals: the edit points, the
transitions and the track layout must be identical; only file names may change.

Usage:
  compare_sequences.py approved.xml swapped.xml
  compare_sequences.py approved.xml swapped.xml --strict-files --json

Exit code 0 when only file names differ (or nothing), 1 when an edit point,
a transition or a track changed. Standard library only.
"""
from __future__ import annotations

import argparse
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


def _text(el, tag, default=""):
    found = el.find(tag)
    return found.text.strip() if found is not None and found.text else default


def _top_sequence(root: ET.Element, name: str | None) -> ET.Element:
    candidates = [root] if root.tag == "sequence" else list(root.findall("sequence")) or list(root.iter("sequence"))
    if name:
        for s in candidates:
            if _text(s, "name") == name:
                return s
        raise SystemExit(f"no sequence named {name!r}")
    if not candidates:
        raise SystemExit("no <sequence> in this file")
    return candidates[0]


def read(path: Path, sequence: str | None = None) -> dict:
    root = ET.parse(path).getroot()
    files = {}
    for f in root.iter("file"):
        fid, nm = f.get("id"), _text(f, "name")
        if fid and nm:
            files[fid] = nm
    seq = _top_sequence(root, sequence)
    rate = seq.find("rate")
    out = {"name": _text(seq, "name"), "duration": _text(seq, "duration"),
           "timebase": _text(rate, "timebase") if rate is not None else "", "tracks": {}}
    media = seq.find("media")
    for kind in ("video", "audio"):
        k = media.find(kind) if media is not None else None
        if k is None:
            continue
        for i, track in enumerate(k.findall("track"), 1):
            items = []
            for el in track:
                if el.tag == "clipitem":
                    f = el.find("file")
                    fname = files.get(f.get("id"), _text(f, "name")) if f is not None else ""
                    items.append({"type": "clip", "name": _text(el, "name"), "enabled": _text(el, "enabled", "TRUE"),
                                  "start": _text(el, "start"), "end": _text(el, "end"),
                                  "in": _text(el, "in"), "out": _text(el, "out"), "file": fname})
                elif el.tag == "transitionitem":
                    eff = el.find("effect")
                    items.append({"type": "transition", "start": _text(el, "start"), "end": _text(el, "end"),
                                  "alignment": _text(el, "alignment"),
                                  "effect": _text(eff, "name") if eff is not None else ""})
            out["tracks"][f"{'V' if kind == 'video' else 'A'}{i}"] = items
    return out


TIMING = ("type", "start", "end", "in", "out", "alignment", "effect", "enabled")


def diff(a: dict, b: dict) -> tuple[list[str], list[str]]:
    edits, files = [], []
    for key in ("duration", "timebase"):
        if a[key] != b[key]:
            edits.append(f"sequence {key}: {a[key]} -> {b[key]}")
    for t in sorted(set(a["tracks"]) | set(b["tracks"]), key=lambda s: (s[0] != "V", int(s[1:]))):
        ia, ib = a["tracks"].get(t), b["tracks"].get(t)
        if ia is None or ib is None:
            edits.append(f"{t}: track only in {'the second' if ia is None else 'the first'} file")
            continue
        if len(ia) != len(ib):
            edits.append(f"{t}: {len(ia)} items -> {len(ib)} items")
        for n, (x, y) in enumerate(zip(ia, ib), 1):
            changed = [f"{k} {x.get(k, '')} -> {y.get(k, '')}" for k in TIMING if x.get(k, "") != y.get(k, "")]
            label = x.get("name") or x.get("effect") or x["type"]
            if changed:
                edits.append(f"{t} item {n} ({label}): " + ", ".join(changed))
            if x["type"] == "clip" and y["type"] == "clip" and x["file"] != y["file"]:
                files.append(f"{t} item {n}: {x['file']} -> {y['file']}")
    return edits, files


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    p.add_argument("first", type=Path)
    p.add_argument("second", type=Path)
    p.add_argument("--sequence", help="sequence name, if the file has several")
    p.add_argument("--strict-files", action="store_true", help="also fail when file names differ")
    p.add_argument("--json", action="store_true")
    a = p.parse_args(argv)
    edits, files = diff(read(a.first, a.sequence), read(a.second, a.sequence))
    failed = bool(edits) or (a.strict_files and bool(files))
    if a.json:
        print(json.dumps({"edit_changes": edits, "file_changes": files, "passed": not failed}, indent=2))
    else:
        for e in edits:
            print(f"EDIT  {e}")
        for f in files:
            print(f"FILE  {f}")
        print(("PASSED" if not failed else "FAILED") +
              f": {len(edits)} edit changes, {len(files)} file changes")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
