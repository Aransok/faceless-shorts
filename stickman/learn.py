"""Turn real YouTube stats into lessons the next script must follow.

python -m stickman.learn [--db state.db] [--out stickman/lessons.md]

Views are extremely noisy, so every score is
  1. relative: log(views / median of the 20 uploads around it), which removes channel-wide ups and downs
  2. shrunk toward zero by sample size, so 3 lucky videos cannot become a rule
A trait becomes a rule only when its likely range stays clear of zero. Everything else is a guess to test.
"""
from __future__ import annotations

import argparse
import json
import math
import re
import sqlite3
import statistics
from collections import defaultdict
from pathlib import Path

PRIOR_SD = 0.40   # how much a single trait can plausibly move log views
MIN_N = 8         # fewer videos than this is never reported
Z = 1.64          # 90% range
EXPLORE = 0.30    # share of videos that try something untested
SKIP = ("stickman_long", "quiz_longform", "family_game_night", "game_night", "veylorn_story")


def traits_of(row: dict) -> dict[str, str]:
    """Traits readable from any upload. Stickman videos add their own through style_json['traits']."""
    title, tpl = row.get("title") or "", row["template"]
    out = {"topic": "food" if re.search("food|sauce", tpl) else "programming" if tpl == "programming" else "facts",
           "title has a number": "yes" if re.search(r"\d", title) else "no",
           "title is why/how": "yes" if re.match(r"(why|how)\b", title, re.I) else "no",
           "look": row.get("renderer") or "stock footage"}
    try:
        out.update({k: str(v) for k, v in (json.loads(row.get("style_json") or "{}").get("traits") or {}).items()})
    except (ValueError, AttributeError):
        pass
    return out


def relative_scores(rows: list[dict], window: int = 20) -> list[float]:
    """log(views / median views of the neighbouring uploads, itself excluded). rows are in upload order."""
    v = [max(r["views"], 1) for r in rows]
    out = []
    for i in range(len(v)):
        lo = max(0, min(i - window // 2, len(v) - window - 1))
        near = v[lo:i] + v[i + 1:lo + window + 1]
        out.append(math.log(v[i] / max(statistics.median(near), 1)) if near else 0.0)
    return out


def score_traits(rows: list[dict]) -> list[dict]:
    rel = relative_scores(rows)
    noise = statistics.pstdev(rel) or 1.0
    groups: dict[tuple[str, str], list[int]] = defaultdict(list)
    for i, r in enumerate(rows):
        for k, v in traits_of(r).items():
            groups[(k, v)].append(i)
    res = []
    for (k, v), idx in groups.items():
        rest = [rel[i] for i in range(len(rows)) if i not in set(idx) and k in traits_of(rows[i])]
        if len(idx) < MIN_N or len(rest) < MIN_N:
            continue
        diff = statistics.fmean(rel[i] for i in idx) - statistics.fmean(rest)
        var = noise ** 2 * (1 / len(idx) + 1 / len(rest))
        keep = PRIOR_SD ** 2 / (PRIOR_SD ** 2 + var)
        mean, sd = diff * keep, math.sqrt(var * keep)
        res.append({"trait": k, "value": v, "n": len(idx), "effect": math.exp(mean),
                    "low": math.exp(mean - Z * sd), "high": math.exp(mean + Z * sd),
                    "sure": mean - Z * sd > 0 or mean + Z * sd < 0})
    return sorted(res, key=lambda r: -r["effect"])


def line_drops(curve: list[dict], lines: list[list[float]], duration: float) -> list[float]:
    """Share of the current audience lost during each spoken line.

    curve: stats.fetch_retention_curve() points {'elapsed_fraction': 0..1, 'audience_watch_ratio': float}.
    This is the strongest signal we have: one video gives a verdict per line, not one number per video.
    """
    pts = sorted((p["elapsed_fraction"] * duration, p["audience_watch_ratio"]) for p in curve)

    def at(t: float) -> float:
        before = [p for p in pts if p[0] <= t] or pts[:1]
        after = [p for p in pts if p[0] >= t] or pts[-1:]
        (a, x), (b, y) = before[-1], after[0]
        return x if b == a else x + (y - x) * (t - a) / (b - a)
    return [round(1 - at(b) / at(a), 3) if at(a) > 0 else 0.0 for a, b in lines]


def leave_md(store: dict, keep: int = 12) -> list[str]:
    """The lines that lost the most viewers, first line excluded (some loss there is just people swiping)."""
    rows = sorted(((d, t, k) for k, v in store.items() for d, t in v["lines"][1:]), reverse=True)[:keep]
    return [f'- lost {d:.0%} during: "{t}" ({k})' for d, t, k in rows if d > 0] or ["- no data yet, needs videos that are 3 days old"]


def lessons_md(scored: list[dict], total: int, store: dict | None = None) -> str:
    def row(r: dict) -> str:
        return f"- {r['trait']}: **{r['value']}** -> about {r['effect']:.2f}x views (likely {r['low']:.2f}x to {r['high']:.2f}x, {r['n']} videos)"
    sure = [r for r in scored if r["sure"]]
    maybe = [r for r in scored if not r["sure"]]
    return "\n".join([
        "# Shorts lessons", "",
        f"Written by `stickman/learn.py` from {total} real uploads. Do not edit by hand.", "",
        "## Rules (the data is clear enough)", *([row(r) for r in sure] or ["- none yet"]), "",
        "## Guesses (test these, do not rely on them)", *([row(r) for r in maybe] or ["- none yet"]), "",
        "## Lines where viewers left", *leave_md(store or {}), "",
        "## How to use this",
        f"- {round((1 - EXPLORE) * 100)}% of videos follow the rules. {round(EXPLORE * 100)}% try one untested thing.",
        "- Change one trait at a time, and record it in `style_json.traits`.", ""])


def load(db: Path) -> list[dict]:
    con = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
    con.row_factory = sqlite3.Row
    q = ("select template,title,renderer,style_json,views,created_at from videos where views is not null "
         f"and youtube_video_id is not null and template not in ({','.join('?' * len(SKIP))}) order by created_at")
    try:
        return [dict(r) for r in con.execute(q, SKIP)]
    finally:
        con.close()


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", type=Path, default=Path("state.db"))
    ap.add_argument("--out", type=Path, default=Path("stickman/lessons.md"))
    a = ap.parse_args()
    data = load(a.db)
    a.out.write_text(lessons_md(score_traits(data), len(data), json.loads(rp.read_text()) if (rp := a.out.parent / "retention.json").exists() else {}), encoding="utf-8")
    print(a.out.read_text(encoding="utf-8"))
