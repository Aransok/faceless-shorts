"""python -m stickman.long.enqueue : check, render and queue the long video described in out/long.json (keys: slug, title, description, tags,
sources, chapters [[line number, name]], traits). Commit and push afterwards, the publish workflow uploads it."""
import json
import os
import re
import subprocess
import sys
from datetime import datetime, timedelta, timezone

os.environ["STICKMAN_WIDE"] = "1"
from stickman.engine import OUT  # noqa: E402
from stickman.make import ROOT, VOICE, check_frames, run  # noqa: E402
from stickman.publish import LONG  # noqa: E402

DAY, HOUR = 2, timedelta(hours=18, minutes=30)   # Wednesday 18:30 UTC


def problems(m: dict, script: dict, timing: dict) -> list[str]:
    bad = []
    if not 180 <= timing["dur"] <= 600:
        bad.append(f"length {timing['dur']:.0f}s, wanted 180 to 600")
    if any(script.get(k) != v for k, v in VOICE.items() if k != "speed"):
        bad.append("wrong narrator voice")
    if script["lines"][-1].strip()[-1:] not in tuple(".!?"):
        bad.append("last line is not a finished sentence")
    if len({re.sub(r"^https?://(www\.)?", "", u).split("/")[0] for u in m.get("sources", [])}) < 4:
        bad.append("needs 4 independent sources")
    if not 1 <= len(m["title"]) <= 70 or "#shorts" in (m["title"] + m["description"]).lower():
        bad.append("title too long, or #shorts in the text")
    if re.search("[\u2014\u2013]", " ".join(script["lines"]) + m["title"] + m["description"]):
        bad.append("long dash in the text")
    starts = [timing["lines"][i][0] for i, _ in m["chapters"]]
    if len(starts) < 3 or any(b - a < 10 for a, b in zip([0, *starts], starts)):
        bad.append("needs 3 or more chapters of 10 seconds or longer")
    return bad


def slot(taken: list[str], now: datetime) -> str:
    """The next Wednesday evening without a long video, at least 6 hours away."""
    t = now.replace(hour=0, minute=0, second=0, microsecond=0) + HOUR
    while t.weekday() != DAY or t < now + timedelta(hours=6) or t.isoformat() in taken:
        t += timedelta(days=1)
    return t.isoformat()


def main() -> None:
    m = json.loads((ROOT / "out" / "long.json").read_text(encoding="utf-8"))
    slug = m["slug"]
    if not re.fullmatch(r"[a-z][a-z0-9_]{2,40}", slug):
        raise SystemExit("bad slug")
    queue = json.loads(LONG.read_text(encoding="utf-8"))
    key = "stickman-long-" + slug.replace("_", "-")
    if key in {e["key"] for e in queue}:
        raise SystemExit("already queued")
    script = json.loads((ROOT / "stickman" / "long" / f"{slug}.json").read_text(encoding="utf-8"))
    d = OUT / script["name"]
    timing = json.loads((d / "t.json").read_text())   # from python -m stickman.voice, run while drawing
    if [w["w"] for w in timing["words"]] != " ".join(script["lines"]).split():
        raise SystemExit("the voice is older than the script, run stickman.voice again")
    bad = problems(m, script, timing)
    if bad:
        raise SystemExit("rejected: " + "; ".join(bad))
    n = 4
    ps = [subprocess.Popen([sys.executable, "-m", f"stickman.long.{slug}", "part", str(i), str(n)], cwd=ROOT) for i in range(n)]
    if any([p.wait() for p in ps]):
        raise SystemExit("render failed")
    video, thumb = LONG.parent / f"{slug}.mp4", LONG.parent / f"{slug}.jpg"
    run(sys.executable, "-m", "stickman.finish", script["name"], str(video))
    run(sys.executable, "-m", f"stickman.long.{slug}", "thumb")
    run("ffmpeg", "-v", "error", "-y", "-i", str(d / "s_99.00.png"), "-vf", "scale=1280:720", "-q:v", "2", str(thumb))
    bad = check_frames(video, timing["dur"])
    if bad or video.stat().st_size > 95_000_000:
        raise SystemExit("rejected: " + "; ".join(bad or ["file over 95 MB"]))
    stamp = [(0, "Start")] + [(int(timing["lines"][i][0]), name) for i, name in m["chapters"] if i]
    chapters = "\n".join(f"{s // 60}:{s % 60:02d} {name}" for s, name in stamp)
    queue.append({"key": key, "file": video.name, "thumbnail": thumb.name, "publish_at": slot([e["publish_at"] for e in queue], datetime.now(timezone.utc)),
                  "title": m["title"], "description": m["description"].strip() + "\n\n" + chapters + "\n\nThe voice is computer generated. The drawings are made with code.",
                  "tags": m["tags"], "sources": m["sources"], "category_id": "27", "template": "stickman_long", "renderer": "stickman",
                  "traits": m.get("traits", {}), "lines": [[*t, l] for t, l in zip(timing["lines"], script["lines"])]})
    LONG.write_text(json.dumps(queue, indent=1) + "\n", encoding="utf-8")
    print(f"queued {key} for {queue[-1]['publish_at']}")


if __name__ == "__main__":
    main()
