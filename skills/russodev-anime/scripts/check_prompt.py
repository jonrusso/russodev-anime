#!/usr/bin/env python3
"""Gate for an anime video prompt before any paid generation.

Route A (Kling 4.5 Preview, References mode) tags images as <<<image_N>>>.
Route B (Higgsfield Anime Studio video) tags images as @imageN.

Usage:
  check_prompt.py act1.txt --route kling --refs 6 --duration 6
  check_prompt.py scene.txt --route anime-studio --refs 5 --duration 20
  check_prompt.py brief.md --names-only
  cat act1.txt | check_prompt.py - --json

Exit code 0 when there are no errors, 1 otherwise (or on warnings with --strict).
Standard library only.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

KLING_TAG = re.compile(r"<<<image_(\d+)>>>")
STUDIO_TAG = re.compile(r"@image(\d+)\b")
# "0-2s:", "4.5-7s:", "0.0-2.5 |" at the start of a line
RANGE_LINE = re.compile(r"^\s*(\d+(?:\.\d+)?)\s*[-\u2013]\s*(\d+(?:\.\d+)?)\s*s?\s*[:|]", re.M)
# "1 (0-4s)" numbered shots, Anime Studio style
RANGE_SHOT = re.compile(r"^\s*\d+\s*\(\s*(\d+(?:\.\d+)?)\s*[-\u2013]\s*(\d+(?:\.\d+)?)\s*s?\s*\)", re.M)
DURATION_WORD = re.compile(r"\b(\d+(?:\.\d+)?)-second\b")
QUOTED = re.compile(r"\"([^\"]+)\"|\u201c([^\u201d]+)\u201d|\u300c([^\u300d]+)\u300d")
SPEECH_CUE = re.compile(
    r"\b(say|says|said|shout|shouts|shouting|whisper|whispers|speak|speaks|spoken|yells|mutters|TALK|DIALOGUE)\b",
    re.I,
)
JAPANESE = re.compile(r"[\u3040-\u30ff\u3400-\u4dbf\u4e00-\u9fff]")
LATIN = re.compile(r"[A-Za-z]")
TOL = 0.05

# Names that must never reach a generation prompt: franchises, characters, studios.
# Matched as whole words, case-insensitive. Add your own with --block, skip one with --allow.
BLOCKED_NAMES = [
    "naruto", "one piece", "dragon ball", "jujutsu kaisen", "demon slayer", "kimetsu no yaiba",
    "attack on titan", "shingeki no kyojin", "chainsaw man", "my hero academia", "boku no hero",
    "evangelion", "gurren lagann", "kill la kill", "edgerunners", "spy x family", "mob psycho",
    "one punch man", "one-punch man", "sailor moon", "pokemon", "pok\u00e9mon", "gundam", "frieren",
    "solo leveling", "dandadan", "hunter x hunter", "jojo", "cowboy bebop", "sakamoto days",
    "blue lock", "haikyuu", "tekken", "mortal kombat", "genshin", "honkai",
    "studio ghibli", "ghibli", "kyoto animation", "kyoani", "ufotable", "studio trigger",
    "studio bones", "wit studio", "mappa", "production i.g", "comix wave", "science saru",
    "toei animation", "studio madhouse", "makoto shinkai", "hayao miyazaki", "miyazaki",
    "akira toriyama", "pixar", "disney", "dreamworks", "spider-verse",
]

# Names that are also ordinary words: matched only with this exact capitalisation.
CASE_SENSITIVE_NAMES = ["Street Fighter", "Akira", "Bleach", "Arcane", "Trigger", "Madhouse"]

KLING_TESTED_MAX_REFS = 9
KLING_TESTED_MAX_CHARS = 2500
STUDIO_MAX_REFS = 10
STUDIO_MAX_CHARS = 5000
STUDIO_SOFT_CHARS = 4600


def _finding(level: str, code: str, message: str) -> dict:
    return {"level": level, "code": code, "message": message}


def check_names(text: str, allow: list[str], extra: list[str]) -> list[dict]:
    allowed = {a.lower() for a in allow}
    out = []
    for name in BLOCKED_NAMES + [e.lower() for e in extra]:
        if name in allowed:
            continue
        pattern = re.compile(r"(?<![A-Za-z])" + re.escape(name) + r"(?![A-Za-z])", re.I)
        m = pattern.search(text)
        if m:
            out.append(_finding("ERROR", "blocked_name",
                                f"'{m.group(0)}' names someone else's work; describe the technique instead"))
    for name in CASE_SENSITIVE_NAMES:
        if name.lower() in allowed:
            continue
        if re.search(r"(?<![A-Za-z])" + re.escape(name) + r"(?![A-Za-z])", text):
            out.append(_finding("WARN", "possible_name",
                                f"'{name}' may name someone else's work; if it does, describe the technique instead"))
    return out


def detect_route(text: str, route: str) -> tuple[str, list[dict]]:
    has_k, has_s = bool(KLING_TAG.search(text)), bool(STUDIO_TAG.search(text))
    if has_k and has_s:
        return route if route != "auto" else "kling", [
            _finding("ERROR", "mixed_tags", "prompt mixes <<<image_N>>> (Kling) and @imageN (Anime Studio) tags")]
    if route != "auto":
        return route, []
    return ("anime-studio" if has_s else "kling"), []


def check_tags(text: str, route: str, refs: int | None) -> list[dict]:
    out = []
    pattern = STUDIO_TAG if route == "anime-studio" else KLING_TAG
    nums = sorted({int(n) for n in pattern.findall(text)})
    if not nums:
        out.append(_finding("WARN", "no_image_tags",
                            "no image tags in the prompt; the references will be used without a role"))
        return out
    top = nums[-1]
    missing = [n for n in range(1, top + 1) if n not in nums]
    if nums[0] < 1:
        out.append(_finding("ERROR", "tag_zero", "image tags start at 1"))
    if missing:
        out.append(_finding("ERROR", "tag_gap", f"image tags skip {missing}; every attached image needs its number"))
    if refs is not None:
        if top > refs:
            out.append(_finding("ERROR", "tag_over_refs", f"prompt cites image {top} but only {refs} are attached"))
        elif top < refs:
            out.append(_finding("WARN", "unused_refs", f"{refs} images attached, the prompt cites only up to {top}"))
    if route == "anime-studio" and top > STUDIO_MAX_REFS:
        out.append(_finding("ERROR", "too_many_refs", f"Anime Studio takes up to {STUDIO_MAX_REFS} images, found {top}"))
    if route == "kling" and top > KLING_TESTED_MAX_REFS:
        out.append(_finding("WARN", "refs_untested", f"{top} images: we tested up to {KLING_TESTED_MAX_REFS}"))
    return out


def find_ranges(text: str) -> list[tuple[int, float, float]]:
    found = [(m.start(), float(m.group(1)), float(m.group(2))) for m in RANGE_LINE.finditer(text)]
    found += [(m.start(), float(m.group(1)), float(m.group(2))) for m in RANGE_SHOT.finditer(text)]
    return sorted(found)


def check_ranges(text: str, route: str, duration: float | None) -> list[dict]:
    out = []
    if duration is None:
        m = DURATION_WORD.search(text)
        duration = float(m.group(1)) if m else None
    ranges = find_ranges(text)
    if not ranges:
        out.append(_finding("WARN", "no_time_ranges",
                            "no time ranges; the model will pace the action itself"))
        return out
    prev_end = 0.0
    for i, (_, a, b) in enumerate(ranges):
        if b <= a:
            out.append(_finding("ERROR", "range_backwards", f"range {a:g}-{b:g}s ends before it starts"))
        if i == 0 and abs(a) > TOL:
            out.append(_finding("ERROR", "range_not_from_zero", f"first range starts at {a:g}s, not 0"))
        if i > 0 and abs(a - prev_end) > TOL:
            kind = "gap" if a > prev_end else "overlap"
            out.append(_finding("ERROR", f"range_{kind}", f"{kind} between {prev_end:g}s and {a:g}s"))
        prev_end = b
    if duration is not None and abs(prev_end - duration) > TOL:
        out.append(_finding("ERROR", "range_duration",
                            f"ranges end at {prev_end:g}s but the take is {duration:g}s"))
    if duration is None:
        out.append(_finding("WARN", "no_duration", "duration unknown: pass --duration to check the last range"))
    if route == "anime-studio" and RANGE_SHOT.search(text):
        out.append(_finding("INFO", "tempo_auto", "numbered shot ranges need tempo: Auto in Anime Studio"))
    return out


def check_speech(text: str, lang: str) -> list[dict]:
    out = []
    spoken = 0
    for line in text.splitlines():
        if not SPEECH_CUE.search(line):
            continue
        for groups in QUOTED.findall(line):
            q = next(g for g in groups if g)
            spoken += 1
            if lang == "ja" and (LATIN.search(q) or not JAPANESE.search(q)):
                out.append(_finding("ERROR", "speech_not_japanese",
                                    f"spoken line \"{q}\" is not in Japanese script"))
    if spoken == 0:
        out.append(_finding("INFO", "no_spoken_line", "no quoted spoken line found"))
    return out


def check_bans(text: str) -> list[dict]:
    out = []
    low = text.lower()
    if "no subtitles" not in low and "no captions" not in low:
        out.append(_finding("ERROR", "no_subtitles_missing",
                            "add 'no subtitles': subtitles go in the edit as SRT"))
    for phrase in ("no text", "no logos", "no watermark"):
        if phrase not in low:
            out.append(_finding("WARN", phrase.replace(" ", "_") + "_missing", f"add '{phrase}'"))
    return out


def check_camera_and_hits(text: str) -> list[dict]:
    out = []
    if re.search(r"dolly[- ]zoom|vertigo|zolly", text, re.I) and not re.search(r"multiplane|rigid", text, re.I):
        out.append(_finding("WARN", "dolly_zoom",
                            "dolly zoom over buildings bent them in our tests; ask for a rigid multiplane "
                            "or do the vertigo in the edit"))
    flashes = len(re.findall(r"\bflash", text, re.I))
    each = any(re.search(r"\beach\b", s, re.I) and re.search(r"flash", s, re.I) for s in re.split(r"[.;\n]", text))
    if flashes > 1 or each:
        out.append(_finding("WARN", "many_flashes",
                            "more than one impact flash; keep it for the decisive hit and cut the others"))
    if not re.search(r"identical|same look|exactly as|exactly the same", text, re.I):
        out.append(_finding("WARN", "no_identity_line",
                            "no line locking faces and outfits to the sheets in every frame"))
    if not re.search(r"SPACE RULE|POSITIONS|CAMERA RULE", text):
        out.append(_finding("INFO", "no_space_rule",
                            "no SPACE RULE: say where each character is until which event"))
    return out


def check_length(text: str, route: str) -> list[dict]:
    n = len(text)
    if route == "anime-studio":
        if n > STUDIO_MAX_CHARS:
            return [_finding("ERROR", "too_long", f"{n} characters; Anime Studio takes {STUDIO_MAX_CHARS}. "
                                                  "Split the scene at a natural cut")]
        if n > STUDIO_SOFT_CHARS:
            return [_finding("WARN", "near_limit", f"{n} characters; keep under about {STUDIO_SOFT_CHARS}")]
    elif n > KLING_TESTED_MAX_CHARS:
        return [_finding("WARN", "long_prompt", f"{n} characters; our Kling prompts were 1,850 to 2,090")]
    return []


def check(text: str, route: str = "auto", refs: int | None = None, duration: float | None = None,
          lang: str = "ja", allow: list[str] | None = None, block: list[str] | None = None,
          names_only: bool = False) -> dict:
    allow, block = allow or [], block or []
    findings = check_names(text, allow, block)
    resolved = route
    if not names_only:
        resolved, mixed = detect_route(text, route)
        findings += mixed
        findings += check_tags(text, resolved, refs)
        findings += check_ranges(text, resolved, duration)
        findings += check_speech(text, lang)
        findings += check_bans(text)
        findings += check_camera_and_hits(text)
        findings += check_length(text, resolved)
    errors = sum(f["level"] == "ERROR" for f in findings)
    warnings = sum(f["level"] == "WARN" for f in findings)
    return {"route": resolved, "characters": len(text), "errors": errors, "warnings": warnings,
            "passed": errors == 0, "findings": findings}


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    p.add_argument("prompt", help="prompt file, or - for stdin")
    p.add_argument("--route", choices=["auto", "kling", "anime-studio"], default="auto")
    p.add_argument("--refs", type=int, help="number of images attached to the call")
    p.add_argument("--duration", type=float, help="take length in seconds")
    p.add_argument("--lang", choices=["ja", "en", "any"], default="ja", help="language of spoken lines")
    p.add_argument("--allow", action="append", default=[], help="a blocked name you own the rights to")
    p.add_argument("--block", action="append", default=[], help="an extra name to block")
    p.add_argument("--names-only", action="store_true", help="only check for blocked names (for briefs)")
    p.add_argument("--strict", action="store_true", help="fail on warnings too")
    p.add_argument("--json", action="store_true")
    a = p.parse_args(argv)
    text = sys.stdin.read() if a.prompt == "-" else Path(a.prompt).read_text(encoding="utf-8")
    r = check(text, a.route, a.refs, a.duration, a.lang, a.allow, a.block, a.names_only)
    if a.json:
        print(json.dumps(r, ensure_ascii=False, indent=2))
    else:
        for f in r["findings"]:
            print(f"{f['level']:5} {f['code']}: {f['message']}")
        verdict = "PASSED" if r["passed"] and not (a.strict and r["warnings"]) else "FAILED"
        print(f"{verdict} the check ({r['route']}, {r['characters']} characters, "
              f"{r['errors']} errors, {r['warnings']} warnings)")
    failed = not r["passed"] or (a.strict and r["warnings"] > 0)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
