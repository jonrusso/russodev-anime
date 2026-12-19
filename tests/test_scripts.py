"""Tests for the russodev-anime scripts. Run: python3 -m pytest -q tests"""
from __future__ import annotations

import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "russodev-anime"
sys.path.insert(0, str(SKILL / "scripts"))

import check_prompt  # noqa: E402
import compare_sequences  # noqa: E402

HAS_FFMPEG = shutil.which("ffmpeg") is not None and shutil.which("ffprobe") is not None

GOOD = """6-second Japanese TV anime fight, original characters.
VERA (<<<image_1>>>), 19, black bob, lime gloves.
NINA (<<<image_2>>>), 17, gold glasses.
Place: the rooftop gym of <<<image_3>>>.
SPACE RULE: both inside the gym until VERA goes through the skylight.
0-2s: camera glued to the ceiling; VERA drops past the lens.
2-4s: orbit; one held pose, then the decisive kick with a one-frame inverted impact flash.
4-6s: low skim; NINA pushes her glasses up.
Audio: wind, whoosh. Spoken Japanese only: NINA, quiet and cool, says "甘い。".
Keep both faces, outfits and colors identical to <<<image_1>>> and <<<image_2>>> in every frame; no text, no logos, no watermark, no subtitles.
"""


def codes(result, level=None):
    return {f["code"] for f in result["findings"] if level is None or f["level"] == level}


# ---------- check_prompt ----------

def test_good_prompt_passes():
    r = check_prompt.check(GOOD, refs=3, duration=6)
    assert r["passed"], r["findings"]
    assert r["route"] == "kling"
    assert r["warnings"] == 0


def test_missing_subtitles_ban_fails():
    r = check_prompt.check(GOOD.replace(", no subtitles", ""), refs=3)
    assert "no_subtitles_missing" in codes(r, "ERROR")


def test_gap_in_ranges_fails():
    r = check_prompt.check(GOOD.replace("2-4s:", "2.5-4s:"), refs=3)
    assert "range_gap" in codes(r, "ERROR")


def test_ranges_must_reach_duration():
    r = check_prompt.check(GOOD, refs=3, duration=7)
    assert "range_duration" in codes(r, "ERROR")


def test_english_line_fails():
    r = check_prompt.check(GOOD.replace('"甘い。"', '"Gotcha!"'), refs=3)
    assert "speech_not_japanese" in codes(r, "ERROR")


def test_franchise_name_fails_and_generic_words_pass():
    assert "blocked_name" in codes(check_prompt.check("Draw it like Naruto.", names_only=True), "ERROR")
    assert check_prompt.check("A Brazilian street fighter with a feral grin.", names_only=True)["passed"]
    assert check_prompt.check("Draw it like Naruto.", names_only=True, allow=["naruto"])["passed"]


def test_tag_gap_and_over_refs():
    r = check_prompt.check(GOOD.replace("<<<image_3>>>", "<<<image_4>>>"), refs=4)
    assert "tag_gap" in codes(r, "ERROR")
    r = check_prompt.check(GOOD, refs=2)
    assert "tag_over_refs" in codes(r, "ERROR")


def test_dolly_zoom_warns_unless_rigid_multiplane():
    dz = GOOD.replace("4-6s: low skim;", "4-6s: dolly zoom vertigo on her face;")
    assert "dolly_zoom" in codes(check_prompt.check(dz, refs=3), "WARN")
    fixed = dz.replace("dolly zoom vertigo on her face", "anime multiplane vertigo, every building rigid")
    assert "dolly_zoom" not in codes(check_prompt.check(fixed, refs=3))


def test_many_flashes_warns():
    r = check_prompt.check(GOOD.replace("4-6s: low skim;", "4-6s: three hits, each with an impact flash;"), refs=3)
    assert "many_flashes" in codes(r, "WARN")


def test_mixed_tags_fail():
    r = check_prompt.check(GOOD + "\nAlso @image4.", refs=4)
    assert "mixed_tags" in codes(r, "ERROR")


def test_anime_studio_route():
    scene = """SOUND: wind, a punch crack. Spoken Japanese, VERA, laughing, says "楽しくなってきた！".
CHARACTERS: VERA is @image1, NINA is @image2, the rooftops @image3.
POSITIONS: VERA on the left, NINA on the right.
SHOTS:
1 (0-4s) wide, both on the ledges.
2 (4-8s) close on the clash, one inverted impact flash.
Each character keeps exactly the same look. No text, no logos, no watermark, no subtitles."""
    r = check_prompt.check(scene, route="anime-studio", refs=3, duration=8)
    assert r["passed"], r["findings"]
    assert "tempo_auto" in codes(r, "INFO")
    r = check_prompt.check(scene.replace("@image3", "@image11"), route="anime-studio", refs=11, duration=8)
    assert "too_many_refs" in codes(r, "ERROR")
    r = check_prompt.check(scene + " x" * 2600, route="anime-studio", refs=3, duration=8)
    assert "too_long" in codes(r, "ERROR")


def test_published_example_prompts_have_no_errors():
    text = (SKILL / "assets" / "examples" / "vera-nina-prompts.md").read_text(encoding="utf-8")
    blocks = re.findall(r"```text\n(.*?)```", text, re.S)
    assert len(blocks) >= 9
    for b in blocks:
        names_only = "<<<image_" not in b
        r = check_prompt.check(b, names_only=names_only)
        assert r["passed"], (b[:60], r["findings"])


def test_cli_exit_codes(tmp_path):
    good, bad = tmp_path / "good.txt", tmp_path / "bad.txt"
    good.write_text(GOOD, encoding="utf-8")
    bad.write_text(GOOD.replace(", no subtitles", ""), encoding="utf-8")
    script = SKILL / "scripts" / "check_prompt.py"
    assert subprocess.run([sys.executable, script, good, "--refs", "3", "--duration", "6"]).returncode == 0
    assert subprocess.run([sys.executable, script, bad, "--refs", "3"], capture_output=True).returncode == 1


# ---------- compare_sequences ----------

XML = """<?xml version="1.0" encoding="UTF-8"?>
<xmeml version="4"><sequence id="seq"><name>cut</name><duration>100</duration>
<rate><timebase>24</timebase><ntsc>FALSE</ntsc></rate>
<media><video><track>
<clipitem id="c1"><name>act1_B</name><enabled>TRUE</enabled><start>0</start><end>50</end><in>22</in><out>72</out>
<file id="f1"><name>{f1}</name></file></clipitem>
<clipitem id="c2"><name>act2_A</name><enabled>TRUE</enabled><start>50</start><end>100</end><in>19</in><out>69</out>
<file id="f2"><name>{f2}</name></file></clipitem>
</track></video>
<audio><track>
<clipitem id="a1"><name>act1_B</name><start>0</start><end>-1</end><in>22</in><out>74</out><file id="f1"/></clipitem>
<transitionitem><start>48</start><end>52</end><alignment>center</alignment><effect><name>Constant Power</name></effect></transitionitem>
<clipitem id="a2"><name>act2_A</name><start>-1</start><end>100</end><in>{ain}</in><out>69</out><file id="f2"/></clipitem>
</track></audio></media></sequence></xmeml>"""


def write(tmp_path, name, **kw):
    vals = {"f1": "act1_B.mp4", "f2": "act2_A.mp4", "ain": "17"}
    vals.update(kw)
    p = tmp_path / name
    p.write_text(XML.format(**vals), encoding="utf-8")
    return p


def test_media_swap_passes(tmp_path):
    a = write(tmp_path, "a.xml")
    b = write(tmp_path, "b.xml", f1="act1_B_1080p.mp4", f2="act2_A_1080p.mp4")
    edits, files = compare_sequences.diff(compare_sequences.read(a), compare_sequences.read(b))
    assert edits == []
    assert len(files) == 4  # two video clips and two audio clips changed file


def test_shifted_audio_is_caught(tmp_path):
    a = write(tmp_path, "a.xml")
    b = write(tmp_path, "b.xml", ain="21")
    edits, _ = compare_sequences.diff(compare_sequences.read(a), compare_sequences.read(b))
    assert any("in 17 -> 21" in e for e in edits)


def test_lost_transition_is_caught(tmp_path):
    a = write(tmp_path, "a.xml")
    text = XML.format(f1="act1_B.mp4", f2="act2_A.mp4", ain="17")
    text = re.sub(r"<transitionitem>.*?</transitionitem>", "", text, flags=re.S)
    b = tmp_path / "b.xml"
    b.write_text(text, encoding="utf-8")
    assert compare_sequences.main([str(a), str(b)]) == 1


# ---------- ffmpeg-based ----------

def make_clip(path: Path, src: str, size: str, seconds: float = 2.0):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"{src}=size={size}:rate=24",
                    "-t", str(seconds), "-pix_fmt", "yuv420p", str(path)], check=True)


@pytest.mark.skipif(not HAS_FFMPEG, reason="ffmpeg not installed")
def test_same_take(tmp_path):
    import same_take
    draft, final, other = tmp_path / "draft.mp4", tmp_path / "final.mp4", tmp_path / "other.mp4"
    make_clip(draft, "testsrc2", "848x480")
    make_clip(final, "testsrc2", "1888x1072")
    make_clip(other, "mandelbrot", "848x480")
    assert same_take.compare(draft, final)["same_take"]
    assert not same_take.compare(draft, other)["same_take"]


@pytest.mark.skipif(not HAS_FFMPEG, reason="ffmpeg not installed")
def test_drafts_sheet(tmp_path):
    pytest.importorskip("PIL")
    import drafts_sheet
    from PIL import Image
    clips = []
    for i, src in enumerate(["testsrc2", "mandelbrot"]):
        c = tmp_path / f"d{i}.mp4"
        make_clip(c, src, "424x240")
        clips.append(c)
    out = drafts_sheet.build(clips, tmp_path / "sheet.jpg", frames=3, frame_width=160)
    img = Image.open(out)
    assert img.width == 150 + 3 * (160 + 6) + 6
    assert img.height > 2 * 80
