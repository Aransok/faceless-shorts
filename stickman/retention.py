"""python -m stickman.retention : which spoken line loses the audience. Needs the YouTube secrets.

For every stickman video that has been public for 3 days or more, fetch the real retention curve once a week and save the loss per line to
stickman/retention.json. learn.py turns that into advice for the next script.
"""
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path

from stickman.learn import line_drops

STORE = Path(__file__).resolve().parent / "retention.json"
QUEUE = Path(__file__).resolve().parent.parent / "assets" / "promo" / "stickman" / "manifest.json"


def main() -> None:
    from pipeline.stats import _load_video_log, fetch_retention_curve
    store = json.loads(STORE.read_text()) if STORE.exists() else {}
    lines = {e["key"]: e["lines"] for e in json.loads(QUEUE.read_text()) if e.get("lines")}
    now = datetime.now(timezone.utc)
    for r in _load_video_log():
        key, old = r["video_id"], store.get(r["video_id"])
        public = datetime.fromisoformat(r.get("scheduled_publish_at") or r["uploaded_at"])
        if key not in lines or now - public < timedelta(days=3) or (old and now - datetime.fromisoformat(old["at"]) < timedelta(days=7)):
            continue
        try:
            curve = fetch_retention_curve(r["youtube_video_id"])
        except Exception as exc:  # stats are a bonus, they must never stop a publish run
            print(f"no curve for {key}: {exc}")
            continue
        if curve:
            drops = line_drops(curve, [x[:2] for x in lines[key]], lines[key][-1][1])
            store[key] = {"at": now.isoformat(), "lines": [[d, x[2]] for d, x in zip(drops, lines[key])]}
    STORE.write_text(json.dumps(store, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"retention for {len(store)} video(s)")


if __name__ == "__main__":
    main()
