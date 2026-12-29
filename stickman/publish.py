"""Upload job: publish one stickman Short. Runs no generated code, it only handles finished files.

python -m stickman.publish [--fresh DIR] [--limit 1]

Order: the fresh video made today (if the make job delivered one), else the oldest unpublished video in
assets/promo/stickman/manifest.json. So a broken token or a bad scene never means a silent day while the queue lasts.
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

from pipeline.state import DB_PATH, get_video, init_db, update_video

ROOT = Path(__file__).resolve().parent.parent
QUEUE = ROOT / "assets" / "promo" / "stickman" / "manifest.json"
SCENES = ROOT / "stickman" / "scenes"
SLUG = re.compile(r"[a-z][a-z0-9_]{2,40}")


def read_fresh(folder: Path) -> dict | None:
    """The make job's output, checked field by field because a model wrote it."""
    meta = folder / "meta.json"
    if not meta.exists():
        return None
    m = json.loads(meta.read_text(encoding="utf-8"))
    slug = str(m.get("slug", ""))
    if not SLUG.fullmatch(slug) or not (folder / "video.mp4").exists():
        raise ValueError(f"bad fresh video folder: slug={slug!r}")
    title = re.sub(r"[<>]", "", str(m["title"])).strip()[:100]
    if not title:
        raise ValueError("fresh video has no title")
    return {"key": f"stickman-{slug}", "path": folder / "video.mp4", "title": title,
            "description": re.sub(r"[<>]", "", str(m["description"]))[:4500],
            "tags": [str(t)[:40] for t in m.get("tags", [])][:15],
            "traits": {str(k)[:40]: str(v)[:60] for k, v in (m.get("traits") or {}).items()},
            "lines": m.get("lines"), "privacy": m.get("privacy", "private"), "slug": slug}


def candidates(fresh: dict | None, queue: list[dict], done: set[str]) -> list[dict]:
    items = ([fresh] if fresh else []) + [{**e, "path": QUEUE.parent / e["file"]} for e in queue]
    return [e for e in items if e["key"] not in done]


def body(e: dict) -> dict:
    return {"snippet": {"title": e["title"], "description": e["description"], "tags": e.get("tags", []), "categoryId": "27"},
            "status": {"privacyStatus": e.get("privacy", "public"), "selfDeclaredMadeForKids": False}}


def register(e: dict, youtube_id: str, db: Path = DB_PATH) -> None:
    """A state.db row, so the stats sync and the learner see this video."""
    init_db(db)
    if get_video(e["key"], db) is None:
        now = datetime.now(timezone.utc).isoformat()
        with sqlite3.connect(db) as con:
            con.execute("insert into videos (id, template, status, topic, created_at, updated_at) values (?,?,?,?,?,?)",
                        (e["key"], "stickman", "uploaded", e["title"], now, now))
    update_video(e["key"], db, title=e["title"], description=e["description"], youtube_video_id=youtube_id, renderer="stickman",
                 cta_comment_posted=1, style_json=json.dumps({"traits": e.get("traits") or {}, "lines": e.get("lines")}))


def keep_scene(folder: Path, slug: str) -> None:
    """Save the new scene as text, so tomorrow's run knows the topic is used and can reuse the drawings."""
    for ext in ("json", "py"):
        src = folder / f"scene.{ext}"
        if src.exists() and src.stat().st_size < 200_000:
            shutil.copyfile(src, SCENES / f"{slug}.{ext}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--fresh", type=Path)
    ap.add_argument("--limit", type=int, default=1)
    a = ap.parse_args()
    from pipeline.upload import VIDEOS_LOG_PATH, _load_credentials
    log = json.loads(VIDEOS_LOG_PATH.read_text(encoding="utf-8"))
    fresh = None
    try:
        fresh = read_fresh(a.fresh) if a.fresh and a.fresh.exists() else None
    except (KeyError, ValueError) as exc:
        print(f"fresh video rejected, using the queue: {exc}")
    todo = candidates(fresh, json.loads(QUEUE.read_text(encoding="utf-8")), {r["video_id"] for r in log})
    print(f"fresh: {fresh['key'] if fresh else 'none'}, waiting: {len(todo)}")
    if not todo:
        print("::error::Nothing to publish: no new video was made and the queue is empty.")
        return 1
    from googleapiclient.discovery import build
    from googleapiclient.http import MediaFileUpload
    youtube = build("youtube", "v3", credentials=_load_credentials())
    for e in todo[:a.limit]:
        media = MediaFileUpload(str(e["path"]), mimetype="video/mp4", resumable=True)
        youtube_id = youtube.videos().insert(part="snippet,status", body=body(e), media_body=media).execute(num_retries=3)["id"]
        print(f"uploaded {e['key']} ({e.get('privacy', 'public')}): https://youtu.be/{youtube_id}")
        log.append({"video_id": e["key"], "youtube_video_id": youtube_id, "uploaded_at": datetime.now(timezone.utc).isoformat(),
                    "template": "stickman", "approach": None, "renderer": "stickman"})
        VIDEOS_LOG_PATH.write_text(json.dumps(log, indent=2), encoding="utf-8")
        register(e, youtube_id)
        if e is fresh:
            keep_scene(a.fresh, e["slug"])
    left = len([e for e in todo[a.limit:] if e is not fresh])
    if left < 2:
        print(f"::warning::Only {left} ready video(s) left in the stickman queue.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
