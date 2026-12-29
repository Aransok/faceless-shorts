"""Feelings for the narrator. Write tags in a script line: "{quiet} It was dark. {pause 0.5} {shock} And then, BANG!"

A feeling holds until the next tag or the end of the line. Same voice always, only its speed, melody, loudness and colour change.
"""
from __future__ import annotations

import re

import numpy as np

TAG = re.compile(r"\{(\w+)(?:\s+([\d.]+))?\}\s*")
#            speed, semitones up, melody size, loudness dB, colour: (other voice, share)
FEEL = {
    "normal":  (1.00, 0.0, 1.15, 0.0, None),
    "excited": (1.07, 1.6, 1.50, 1.5, ("am_fenrir", .25)),
    "quiet":   (0.90, -1.2, 0.85, -5.0, ("am_michael", .20)),
    "serious": (0.90, -1.6, 0.90, 0.0, ("am_michael", .30)),
    "sad":     (0.86, -1.8, 0.70, -2.5, ("am_michael", .25)),
    "angry":   (1.03, 0.8, 1.65, 3.0, ("am_fenrir", .35)),
    "curious": (0.96, 1.0, 1.45, 0.0, None),
    "deadpan": (0.93, -1.0, 0.40, -0.5, None),
    "shock":   (0.97, 3.0, 1.70, 2.5, ("am_fenrir", .30)),
    "warm":    (0.94, -0.6, 1.10, -0.5, ("am_michael", .20)),
}


def clean(line: str) -> str:
    """The words without the tags, for captions and checks."""
    return re.sub(r"\s+", " ", TAG.sub("", line)).strip()


def pieces(line: str) -> list[tuple[str, str, float]]:
    """[(feeling, text, silence before it in seconds)]"""
    out, feel, wait, at = [], "normal", 0.0, 0
    for m in [*TAG.finditer(line), None]:
        text = line[at:m.start() if m else len(line)].strip()
        if text:
            out.append((feel, text, wait))
            wait = 0.0
        if m:
            name, at = m[1], m.end()
            if name == "pause":
                wait += min(2.0, float(m[2] or .4))
            elif name in FEEL:
                feel = name
            else:
                raise ValueError(f"unknown feeling {name!r}, use one of {', '.join(FEEL)} or pause")
    return out


def melody(a: np.ndarray, sr: int, semis: float, size: float, rise: bool = False) -> np.ndarray:
    """Move the pitch and make its ups and downs bigger or smaller, without changing the length."""
    import parselmouth
    from parselmouth.praat import call
    man = call(parselmouth.Sound(a.astype("float64"), sr), "To Manipulation", .01, 65, 400)
    tier = call(man, "Extract pitch tier")
    n = call(tier, "Get number of points")
    if n < 3:
        return a
    t = np.array([call(tier, "Get time from index", i + 1) for i in range(n)])
    f = np.log2([call(tier, "Get value at index", i + 1) for i in range(n)])
    mid = np.median(f)
    g = mid + (f - mid) * size + semis / 12
    if rise:   # a question goes up at the end
        g += np.clip((t - (t[-1] - .35)) / .35, 0, 1) * 3 / 12
    call(tier, "Remove points between", 0, len(a) / sr)
    for x, y in zip(t, np.clip(2 ** g, 70, 380)):
        call(tier, "Add point", float(x), float(y))
    call([tier, man], "Replace pitch tier")
    return call(man, "Get resynthesis (overlap-add)").values[0].astype("float32")


def act(line: str, say, sr: int) -> np.ndarray:
    """say(text, speed factor, colour) -> audio. Returns the whole acted line."""
    out = []
    for feel, text, wait in pieces(line):
        speed, semis, size, db, colour = FEEL[feel]
        a = say(text, speed, colour)
        loud = np.where(np.abs(a) > .01)[0]
        a = a[max(0, loud[0] - int(.03 * sr)):loud[-1] + int(.07 * sr)]
        a = melody(a, sr, semis, size, rise=text.rstrip().endswith("?") and feel != "deadpan") * 10 ** (db / 20)
        k = min(len(a) // 2, int(.012 * sr))
        a[:k] *= np.linspace(0, 1, k)
        a[-k:] *= np.linspace(1, 0, k)
        out += [np.zeros(int((wait or (.10 if out else 0)) * sr), "float32"), a]
    return np.concatenate(out)
