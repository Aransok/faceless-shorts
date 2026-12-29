"""The style test: which way of telling a story keeps people watching? Runs by itself, see TRIAL.md.

python -m stickman.trial next            style of the next video, with its rules
python -m stickman.trial todo            how many videos to make today
python -m stickman.trial fetch           watch numbers from YouTube (needs the YouTube secrets)
python -m stickman.trial report          who is winning, written to stickman/trial_result.md and lessons.md
"""
from __future__ import annotations

import json
import random
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
QUEUE = HERE.parent / "assets" / "promo" / "stickman" / "manifest.json"
STATS, RESULT, LESSONS = HERE / "trial_stats.json", HERE / "trial_result.md", HERE / "lessons.md"
STYLES = ("normal", "mystery", "fast")
START, END = datetime(2026, 12, 31, 13, tzinfo=timezone.utc), datetime(2027, 1, 6, 21, tzinfo=timezone.utc)
SLOTS_UTC = (13, 17, 21)
MIN_PER_STYLE, SURE, LAST_CALL = 6, 0.90, END + timedelta(days=17)
GROUPS = ("everyday", "story")   # what the video is about, see TOPICS.md
LIMITS = {"normal": (18, 32, 5, 8), "mystery": (18, 32, 5, 8), "fast": (10, 18, 4, 6)}   # seconds from, to, lines from, to


def planned(at: datetime) -> str:
    """Every day has each style once, and every style visits every time of day."""
    day = (at.date() - START.date()).days
    return STYLES[(day + SLOTS_UTC.index(at.hour)) % 3]


def now_() -> datetime:
    return datetime.now(timezone.utc)


def score(s: dict) -> float:
    """Seconds and share watched count the same (YouTube says it ranks on both), so a short video cannot win just by being short."""
    return (s["seconds"] * s["percent"]) ** 0.5


def verdict(stats: dict, now: datetime, draws: int = 4000) -> dict:
    """The winner, or None while the numbers could still be luck."""
    groups = {k: [score(s) for s in stats.values() if s.get("style") == k and s.get("percent") and s.get("views", 0) >= 20 and s.get("hours", 0) >= 60] for k in STYLES}
    out = {"n": {k: len(v) for k, v in groups.items()}, "winner": None, "chance": {}}
    if min(out["n"].values()) < MIN_PER_STYLE:
        return out
    rnd, wins = random.Random(1), dict.fromkeys(STYLES, 0)
    for _ in range(draws):
        mean = {k: sum(rnd.choices(v, k=len(v))) / len(v) for k, v in groups.items()}
        wins[max(mean, key=mean.get)] += 1
    out["chance"] = {k: w / draws for k, w in wins.items()}
    best = max(wins, key=wins.get)
    if out["chance"][best] >= SURE or now > LAST_CALL:
        out["winner"] = best
    return out


def load(p: Path, default):
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else default


def next_style(queue: list[dict], stats: dict, now: datetime) -> str:
    from stickman.publish import next_slot
    after = max([now] + [datetime.fromisoformat(e["publish_at"]) for e in queue if e.get("publish_at")])
    slot = datetime.fromisoformat(next_slot(set(), after))
    plan, won = planned(slot), verdict(stats, now)["winner"]
    if won and sum(1 for e in queue if e.get("publish_at")) % 3:   # after the test: 2 of 3 use the winner, 1 keeps testing
        return won
    return plan


def next_group(queue: list[dict]) -> str:
    """The queue started with 11 stories, 3 or 4 in each style. All new test videos are everyday topics. After that every third is a story."""
    recent = [(e.get("traits") or {}).get("group") for e in queue][-2:]
    slots = [e["publish_at"] for e in queue if e.get("publish_at")]
    return "story" if slots and max(slots) >= END.isoformat() and recent == ["everyday"] * 2 else "everyday"


def todo(queue: list[dict], now: datetime) -> int:
    last = max([now] + [datetime.fromisoformat(e["publish_at"]) for e in queue if e.get("publish_at")])
    missing = sum(1 for d in range(8) for h in SLOTS_UTC if last < (t := (START + timedelta(days=d)).replace(hour=h)) <= END)
    return min(3, missing) if missing else 1


def fetch() -> None:
    """Views, real watchers, seconds and share watched, for each stickman video that is public. Only videos older than 60 hours count for the winner."""
    from googleapiclient.discovery import build
    from pipeline.upload import VIDEOS_LOG_PATH, _load_credentials
    now, stats = now_(), load(STATS, {})
    traits = {e["key"]: e.get("traits") or {} for e in load(QUEUE, [])}
    ids = {}
    for r in load(VIDEOS_LOG_PATH, []):
        public = datetime.fromisoformat(r.get("scheduled_publish_at") or r["uploaded_at"])
        if r.get("template") == "stickman" and timedelta(0) <= now - public <= timedelta(days=30):
            ids[r["youtube_video_id"]] = (r["video_id"], round((now - public).total_seconds() / 3600))
    if ids:
        api = build("youtubeAnalytics", "v2", credentials=_load_credentials())
        rows = api.reports().query(ids="channel==MINE", startDate="2026-12-01", endDate=now.date().isoformat(), dimensions="video",
                                   metrics="views,engagedViews,averageViewDuration,averageViewPercentage,likes",
                                   filters="video==" + ",".join(ids)).execute().get("rows", [])
        for vid, views, engaged, sec, pct, likes in rows:
            key, age = ids[vid]
            stats[key] = {**{t: traits.get(key, {}).get(t) or stats.get(key, {}).get(t) for t in ("style", "group")}, "hours": age, "views": views, "stayed": round(100 * engaged / views) if views else None,
                               "seconds": sec, "percent": round(pct, 1), "likes": likes}
    STATS.write_text(json.dumps(stats, indent=1) + "\n", encoding="utf-8")
    print(f"watch numbers for {len(stats)} video(s)")


def table(stats: dict, v: dict, trait: str = "style", names: tuple = STYLES) -> str:
    def mid(x: list) -> str:
        x = sorted(i for i in x if i is not None)
        return f"{x[len(x) // 2]:.0f}" if x else "?"
    rows = [f"| {trait.capitalize()} | Videos | Stayed, not swiped | Seconds watched | Share watched | Views | Chance it is best |", "|---|---|---|---|---|---|---|"]
    for k in names:
        g = [s for s in stats.values() if s.get(trait) == k]
        rows.append(f"| {k} | {len(g)} | {mid([s['stayed'] for s in g])}% | {mid([s['seconds'] for s in g])} | {mid([s['percent'] for s in g])}% | "
                    f"{mid([s['views'] for s in g])} | {format(v['chance'][k], '.0%') if k in v['chance'] else '?'} |")
    return "\n".join(rows)


def report() -> None:
    stats, now = load(STATS, {}), now_()
    v = verdict(stats, now)
    line = (f"Winner: **{v['winner']}**. 2 of 3 new videos use it, the third keeps testing." if v["winner"]
            else f"No winner yet. Needs {MIN_PER_STYLE} videos per style and {SURE:.0%} certainty.")
    text = f"## Style test\n{line}\n\n{table(stats, v)}\n\n{table(stats, {'chance': {}}, 'group', GROUPS)}\n"
    RESULT.write_text("# Style test result\n\nWritten by `stickman/trial.py`. Middle value per style.\n\n" + text.split("\n", 1)[1], encoding="utf-8")
    if LESSONS.exists():
        LESSONS.write_text(LESSONS.read_text(encoding="utf-8").split("\n## Style test")[0].rstrip() + "\n\n" + text, encoding="utf-8")
    print(text)


def main(cmd: str) -> None:
    if cmd == "next":
        k = next_style(load(QUEUE, []), load(STATS, {}), now_())
        print(f"TOPIC GROUP: {next_group(load(QUEUE, []))}\nSTYLE: {k}\n\n" + (HERE / "TRIAL.md").read_text(encoding="utf-8").split(f"### {k}\n")[1].split("\n#")[0].strip())
    elif cmd == "todo":
        print(todo(load(QUEUE, []), now_()))
    else:
        {"fetch": fetch, "report": report}[cmd]()


if __name__ == "__main__":
    main(sys.argv[1])
