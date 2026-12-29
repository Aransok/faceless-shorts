"""Make job: Opus writes a new Short, then plain code checks and renders it into out/.

python -m stickman.make                 a new video (needs the claude CLI)
python -m stickman.make --rebuild slug  render an existing scene, to test the machine without using Claude
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

from stickman.trial import GROUPS, LIMITS

ROOT = Path(__file__).resolve().parent.parent
SCENES, OUTDIR = ROOT / "stickman" / "scenes", ROOT / "out"
MODEL = os.environ.get("STICKMAN_MODEL", "claude-opus-5-6")
VOICE = {"voice": "am_puck", "speed": 1.12, "pitch": 1.0}   # the narrator, chosen by the owner (the Maple Syrup Heist voice)
TOOLS = "Read,Write,Edit,Glob,Grep,Bash,WebSearch,WebFetch"


def run(*cmd: str, timeout: int = 1500) -> None:
    subprocess.run(cmd, cwd=ROOT, check=True, timeout=timeout)


def ask_opus(topic: str) -> None:
    prompt = (ROOT / "stickman" / "PROMPT.md").read_text(encoding="utf-8")
    if topic:
        prompt += f"\nTODAY'S TOPIC, chosen by the owner: {topic}\n"
    r = subprocess.run(["claude", "-p", "--model", MODEL, "--allowedTools", TOOLS, "--max-turns", "120", "--output-format", "json"],
                       input=prompt, text=True, capture_output=True, cwd=ROOT, timeout=3600)
    print(r.stdout[-1500:], r.stderr[-1500:])
    if r.returncode:
        raise SystemExit("::error::Claude failed. If it says the token is revoked, make a new one with `claude setup-token` "
                         "and save it as the CLAUDE_CODE_OAUTH_TOKEN secret.")


def check_meta(meta: dict, script: dict, timing: dict) -> list[str]:
    """Problems that must stop a video. Empty list means fine."""
    bad, words = [], " ".join(script["lines"])
    style = (meta.get("traits") or {}).get("style")
    if style not in LIMITS:
        return [f"traits.style must be one of {list(LIMITS)}, see python -m stickman.trial next"]
    if meta["traits"].get("group") not in GROUPS:
        bad.append(f"traits.group must be one of {GROUPS}, see stickman/TOPICS.md")
    a, b, low, high = LIMITS[style]
    if not a <= timing["dur"] <= b:
        bad.append(f"length {timing['dur']:.0f}s, wanted {a} to {b} for {style}")
    if not low <= len(script["lines"]) <= high:
        bad.append(f"{len(script['lines'])} lines")
    if any(script.get(k, v) != v for k, v in VOICE.items()):
        bad.append(f"wrong voice settings, must be {VOICE}")
    if script["lines"][-1].strip()[-1:] not in tuple(".!?"):
        bad.append("last line is not a finished sentence")
    if not 1 <= len(meta.get("title", "")) <= 100:
        bad.append("title missing or too long")
    if len({re.sub(r"^https?://(www\.)?", "", u).split("/")[0] for u in meta.get("sources", [])}) < 2:
        bad.append("needs 2 independent sources")
    if re.search(r"[\u2014\u2013]", words + meta.get("title", "") + meta.get("description", "")):
        bad.append("long dash in the text")
    return bad


def check_frames(video: Path, dur: float) -> list[str]:
    """Look at 2 frames a second: no black edges, no blank picture, no frozen stretch over 4 s."""
    import numpy as np
    w, h = 108, 192
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(video), "-vf", f"fps=2,scale={w}:{h}", "-f", "rawvideo", "-pix_fmt", "gray", "-"],
                         capture_output=True, check=True).stdout
    f = np.frombuffer(raw, np.uint8).reshape(-1, h, w).astype(float)
    bad = []
    if len(f) < dur * 2 - 3:
        bad.append("video is shorter than its voice")
    if f.std(axis=(1, 2)).min() < 8:
        bad.append("a frame is almost blank")
    if min(f[:, :, 0].max(), f[:, :, -1].max()) < 4 or any(x[:, :1].max() < 3 and x[:, 3:].mean() > 60 for x in f):
        bad.append("black edge")
    still = longest = 0
    for d in np.abs(np.diff(f, axis=0)).mean(axis=(1, 2)):
        still = still + 1 if d < 0.25 else 0
        longest = max(longest, still)
    if longest > 8:
        bad.append(f"nothing moves for {longest / 2:.0f}s")
    return bad


def build(slug: str, voiced: bool = False) -> tuple[Path, dict]:
    from stickman.engine import OUT
    script = json.loads((SCENES / f"{slug}.json").read_text(encoding="utf-8"))
    if not voiced:
        run(sys.executable, "-m", "stickman.voice", f"stickman/scenes/{slug}.json")
    parts = min(4, os.cpu_count() or 2)
    ps = [subprocess.Popen([sys.executable, "-m", f"stickman.scenes.{slug}", "part", str(i), str(parts)], cwd=ROOT) for i in range(parts)]
    if any([p.wait(timeout=1500) for p in ps]):
        raise SystemExit("::error::render failed")
    video = OUTDIR / "video.mp4"
    run(sys.executable, "-m", "stickman.finish", script["name"], str(video))
    return video, json.loads((OUT / script["name"] / "t.json").read_text())


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--rebuild")
    ap.add_argument("--topic", default=os.environ.get("STICKMAN_TOPIC", ""))
    a = ap.parse_args()
    shutil.rmtree(OUTDIR, ignore_errors=True)
    OUTDIR.mkdir()
    if a.rebuild:
        video, timing = build(a.rebuild)
        bad = check_frames(video, timing["dur"])
        print("checks:", bad or "ok")
        raise SystemExit(1 if bad else 0)
    ask_opus(a.topic)
    meta = json.loads((OUTDIR / "meta.json").read_text(encoding="utf-8"))
    slug = meta["slug"]
    if not re.fullmatch(r"[a-z][a-z0-9_]{2,40}", slug):
        raise SystemExit("::error::bad slug")
    video, timing = build(slug)
    script = json.loads((SCENES / f"{slug}.json").read_text(encoding="utf-8"))
    bad = check_meta(meta, script, timing) + check_frames(video, timing["dur"])
    if bad:
        raise SystemExit("::error::Video rejected: " + "; ".join(bad))
    meta["lines"] = timing["lines"]
    meta["privacy"] = os.environ.get("STICKMAN_VISIBILITY") or "private"
    (OUTDIR / "meta.json").write_text(json.dumps(meta, indent=1), encoding="utf-8")
    for ext in ("json", "py"):
        shutil.copyfile(SCENES / f"{slug}.{ext}", OUTDIR / f"scene.{ext}")
    print(f"made {slug}: {meta['title']}")


if __name__ == "__main__":
    main()
