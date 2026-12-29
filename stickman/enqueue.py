"""python -m stickman.enqueue : check, render and queue the video described in out/meta.json.

Used by whoever made a scene (a Claude session or a person). Picks the next free publish time, writes the mp4 and the
manifest entry. Commit and push afterwards, the publish workflow does the rest.
"""
import json
import re
from datetime import datetime, timezone

from stickman.make import OUTDIR, SCENES, build, check_frames, check_meta
from stickman.publish import QUEUE, SLUG, next_slot


def main() -> None:
    meta = json.loads((OUTDIR / "meta.json").read_text(encoding="utf-8"))
    slug = meta["slug"]
    if not SLUG.fullmatch(slug):
        raise SystemExit(f"bad slug {slug!r}")
    queue = json.loads(QUEUE.read_text(encoding="utf-8"))
    key = "stickman-" + slug.replace("_", "-")
    if key in {e["key"] for e in queue}:
        raise SystemExit(f"{key} is already in the queue")
    script = json.loads((SCENES / f"{slug}.json").read_text(encoding="utf-8"))
    video, timing = build(slug)
    bad = check_meta(meta, script, timing) + check_frames(video, timing["dur"])
    if bad:
        raise SystemExit("rejected: " + "; ".join(bad))
    now = datetime.now(timezone.utc)
    after = max([now] + [datetime.fromisoformat(e["publish_at"]) for e in queue if e.get("publish_at")])
    (QUEUE.parent / f"{slug}.mp4").write_bytes(video.read_bytes())
    queue.append({"key": key, "file": f"{slug}.mp4", "publish_at": next_slot(set(), after), "title": meta["title"],
                  "description": meta["description"], "tags": meta["tags"], "sources": meta["sources"], "traits": meta["traits"],
                  "category_id": "27", "template": "stickman", "renderer": "stickman",
                  "lines": [[*t, re.sub(r"\s+", " ", l)] for t, l in zip(timing["lines"], script["lines"])]})
    QUEUE.write_text(json.dumps(queue, indent=2) + "\n", encoding="utf-8")
    print(f"queued {key} for {queue[-1]['publish_at']}")


if __name__ == "__main__":
    main()
