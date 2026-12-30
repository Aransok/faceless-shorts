"""python -m stickman.long.teaser <long slug> : check, render and queue the Short that sells a long video, described in out/teaser.json
(keys: slug, title, description, tags, sources, traits). It goes public the day after the long video, 15:00 UTC, between two normal
Shorts, so the link to the long video can be set first. It has no test style, so it does not count in the style test."""
import json
import sys
from datetime import datetime, timedelta

from stickman.make import OUTDIR, SCENES, VOICE, build, check_frames
from stickman.publish import LONG, QUEUE, SLUG


def problems(meta: dict, script: dict, dur: float) -> list[str]:
    bad = []
    if not 18 <= dur <= 32:
        bad.append(f"length {dur:.0f}s, wanted 18 to 32")
    if any(script.get(k, v) != v for k, v in VOICE.items()):
        bad.append("wrong narrator voice")
    if script["lines"][-1].strip()[-1:] not in tuple(".!?") or "full video" not in " ".join(script["lines"][-2:]).lower():
        bad.append("must end with a finished sentence that sends people to the full video")
    if not 1 <= len(meta["title"]) <= 70 or any(d in meta["title"] + meta["description"] + " ".join(script["lines"]) for d in "\u2014\u2013"):
        bad.append("title too long, or a long dash in the text")
    return bad


def slot(long_publish_at: str) -> str:
    return (datetime.fromisoformat(long_publish_at) + timedelta(days=1)).replace(hour=15, minute=0).isoformat()


def main(long_slug: str) -> None:
    meta = json.loads((OUTDIR / "teaser.json").read_text(encoding="utf-8"))
    slug, key = meta["slug"], "stickman-" + meta["slug"].replace("_", "-")
    if not SLUG.fullmatch(slug):
        raise SystemExit("bad slug")
    long = next(e for e in json.loads(LONG.read_text(encoding="utf-8")) if e["key"] == "stickman-long-" + long_slug.replace("_", "-"))
    queue = json.loads(QUEUE.read_text(encoding="utf-8"))
    if key in {e["key"] for e in queue}:
        raise SystemExit("already queued")
    script = json.loads((SCENES / f"{slug}.json").read_text(encoding="utf-8"))
    video, timing = build(slug)
    bad = problems(meta, script, timing["dur"]) + check_frames(video, timing["dur"])
    if bad:
        raise SystemExit("rejected: " + "; ".join(bad))
    (QUEUE.parent / f"{slug}.mp4").write_bytes(video.read_bytes())
    traits = {k: v for k, v in (meta.get("traits") or {}).items() if k != "style"} | {"kind": "teaser for a long video"}
    # First in the list, because the last entries decide the topic of the next normal Short.
    queue.insert(0, {"key": key, "file": f"{slug}.mp4", "publish_at": slot(long["publish_at"]), "title": meta["title"], "description": meta["description"],
                     "tags": meta["tags"], "sources": meta["sources"], "traits": traits, "category_id": "27", "template": "stickman",
                     "renderer": "stickman", "lines": [[*t, l] for t, l in zip(timing["lines"], script["lines"])]})
    QUEUE.write_text(json.dumps(queue, indent=2) + "\n", encoding="utf-8")
    print(f"queued {key} for {queue[0]['publish_at']}")


if __name__ == "__main__":
    main(sys.argv[1])
