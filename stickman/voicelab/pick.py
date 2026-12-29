"""python -m stickman.voicelab.pick stickman/long/<slug>.json : takes the 3 recordings of every line from the branch voice-lab and keeps the
clearest one that sounds like our narrator, in out/takes/. Then STICKMAN_TAKES=out/takes python -m stickman.voice stickman/long/<slug>.json"""
import difflib
import io
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

ROOT = Path(__file__).resolve().parents[2]
PITCH = 110   # our narrator, Hz


def norm(s: str) -> list[str]:
    return re.sub(r"[^a-z0-9' ]", "", s.lower().replace("-", " ")).split()


def pitch(a: np.ndarray, sr: int) -> float:
    """Middle pitch of the voiced parts, by autocorrelation."""
    n, lo, hi, found = int(.05 * sr), int(sr / 300), int(sr / 65), []
    for i in range(0, len(a) - n, n // 2):
        x = a[i:i + n] - a[i:i + n].mean()
        if np.sqrt(np.mean(x ** 2)) < .02:
            continue
        r = np.fft.irfft(np.abs(np.fft.rfft(x, 2 * n)) ** 2)[:hi + 1] / np.arange(n, n - hi - 1, -1)
        k = lo + int(np.argmax(r[lo:]))
        if r[k] > .5 * r[0]:
            found.append(sr / k)
    return float(np.median(found)) if found else 0.


def score(words: float, hz: float, pace: float) -> float:
    """pace = letters per second, compared with the normal line of this video."""
    return words - .25 * abs(np.log2(max(hz, 1) / PITCH)) - .3 * max(0., abs(np.log2(pace)) - .35)


def main(script: str) -> None:
    from stickman.voice import heard
    lines = json.loads(Path(script).read_text(encoding="utf-8"))["lines"]
    git = lambda *a: subprocess.run(["git", *a], cwd=ROOT, check=True, capture_output=True).stdout  # noqa: E731
    git("fetch", "-q", "--depth", "1", "origin", "voice-lab")
    files = git("ls-tree", "-r", "--name-only", "FETCH_HEAD").decode().split()
    takes = sorted({f.split("/")[1] for f in files if f.endswith("lines.json")})
    takes = [t for t in takes if json.loads(git("show", f"FETCH_HEAD:voices/{t}/lines.json")) == lines]
    if len(takes) < 2:
        raise SystemExit("the recordings are for another script or not finished, run the workflow voice-lab.yml again")
    clips = []
    for i, line in enumerate(lines):
        row = []
        for t in takes:
            a, sr = sf.read(io.BytesIO(git("show", f"FETCH_HEAD:voices/{t}/{i:03}.flac")), dtype="float32")
            text = " ".join(norm(" ".join(w[0] for w in heard(a, sr))))
            row.append((difflib.SequenceMatcher(None, " ".join(norm(line)), text, autojunk=False).ratio(), pitch(a, sr), len(line) / (len(a) / sr), a, sr))
        clips.append(row)
    normal = np.median([c[2] for row in clips for c in row])
    out, bad = ROOT / "out" / "takes", []
    out.mkdir(parents=True, exist_ok=True)
    for i, row in enumerate(clips):
        words, hz, rate, a, sr = max(row, key=lambda c: score(c[0], c[1], c[2] / normal))
        sf.write(out / f"{i}.wav", a, sr)
        if words < .85 or not 85 < hz < 150:
            bad.append(f"line {i}: words {words:.2f}, pitch {hz:.0f}: {lines[i]}")
    print(f"{len(lines)} lines from {len(takes)} takes", *bad, sep="\n")
    if len(bad) > 3:
        raise SystemExit("too many bad lines, record again or use the normal voice")


if __name__ == "__main__":
    main(sys.argv[1])
