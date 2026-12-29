"""Upload job: put finished stickman Shorts on YouTube as scheduled videos. Runs no generated code.

python -m stickman.publish [--fresh DIR]

Every video in the queue (assets/promo/stickman/manifest.json) has a "publish_at" time. Videos due in the next
HORIZON hours are uploaded now and YouTube makes them public at that minute, so late GitHub runs do not matter.
A fresh video from the make job goes up too: private, or in the next free slot when STICKMAN_VISIBILITY is public.
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import sqlite3
from datetime import datetime, timedelta, timezone
from pathlib import Path

from pipeline.state import DB_PATH, get_video, init_db, update_video

ROOT = Path(__file__).resolve().parent.parent
QUEUE = ROOT / "assets" / "promo" / "stickman" / "manifest.json"
LONG = ROOT / "assets" / "promo" / "stickman_long" / "manifest.json"   # the weekly 16:9 videos, own queue so they never move the Shorts
SCENES = ROOT / "stickman" / "scenes"
SLOTS_UTC = (13, 17, 21)   # 15:00, 19:00 and 23:00 in Sofia (winter time)
HORIZON = timedelta(hours=40)
MAX_PER_DAY = 7            # YouTube refused uploads past about 8 a day on 2026-09-22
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
            "lines": m.get("lines"), "privacy": m.get("privacy", "private"), "slug": slug, "fresh": True}


def candidates(fresh: dict | None, queue: list[dict], done: set[str]) -> list[dict]:
    items = ([fresh] if fresh else []) + [{**e, "path": QUEUE.parent / e["file"]} for e in queue]
    return [e for e in items if e["key"] not in done]


def next_slot(taken: set[str], after: datetime) -> str:
    """First free slot after a moment, as an ISO time."""
    day = after.replace(hour=0, minute=0, second=0, microsecond=0)
    for d in range(400):
        for h in SLOTS_UTC:
            t = day + timedelta(days=d, hours=h)
            if t > after and t.isoformat() not in taken:
                return t.isoformat()
    raise RuntimeError("no free slot in 400 days")


def due(items: list[dict], now: datetime) -> list[dict]:
    """Videos to upload in this run, soonest first."""
    # A fresh video exists only in this run, so it goes up now even when its slot is days away.
    soon = [e for e in items if e.get("fresh") or (e.get("publish_at") and datetime.fromisoformat(e["publish_at"]) <= now + HORIZON)]
    return sorted(soon, key=lambda e: e["publish_at"])


def body(e: dict, now: datetime | None = None) -> dict:
    return {"snippet": {"title": e["title"], "description": e["description"], "tags": e.get("tags", []), "categoryId": "27"},
            "status": status(e, now or datetime.now(timezone.utc))}


def status(e: dict, now: datetime) -> dict:
    out = {"privacyStatus": e.get("privacy", "public"), "selfDeclaredMadeForKids": False}
    at = e.get("publish_at")
    if out["privacyStatus"] == "public" and at and datetime.fromisoformat(at) > now + timedelta(minutes=15):
        out |= {"privacyStatus": "private", "publishAt": datetime.fromisoformat(at).astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
    return out


def register(e: dict, youtube_id: str, db: Path = DB_PATH) -> None:
    """A state.db row, so the stats sync and the learner see this video."""
    init_db(db)
    if get_video(e["key"], db) is None:
        now = datetime.now(timezone.utc).isoformat()
        with sqlite3.connect(db) as con:
            con.execute("insert into videos (id, template, status, topic, created_at, updated_at) values (?,?,?,?,?,?)",
                        (e["key"], e.get("template", "stickman"), "uploaded", e["title"], now, now))
    update_video(e["key"], db, title=e["title"], description=e["description"], youtube_video_id=youtube_id, renderer="stickman",
                 cta_comment_posted=1, style_json=json.dumps({"traits": e.get("traits") or {}, "lines": e.get("lines")}))


def keep_scene(folder: Path, slug: str) -> None:
    """Save the new scene as text, so tomorrow's run knows the topic is used and can reuse the drawings."""
    for ext in ("json", "py"):
        src = folder / f"scene.{ext}"
        if src.exists() and src.stat().st_size < 200_000:
            shutil.copyfile(src, SCENES / f"{slug}.{ext}")


def replaced(queue: list[dict], log: list[dict]) -> list[dict]:
    """Log rows of old versions that must not go public: the new version is up, or the entry says pull_now."""
    done = {r["video_id"] for r in log}
    old = {e["replaces"] for e in queue if e.get("replaces") and (e["key"] in done or e.get("pull_now"))}
    return [r for r in log if r["youtube_video_id"] in old]


def unschedule(youtube, rows: list[dict], log: list[dict], db: Path = DB_PATH) -> None:
    """Take old versions off the schedule. They stay on YouTube as private videos, nothing is deleted. Public ones are left alone."""
    for r in rows:
        vid = r["youtube_video_id"]
        items = youtube.videos().list(part="status", id=vid).execute().get("items", [])
        if items and items[0]["status"]["privacyStatus"] != "private":
            print(f"{vid} is already public, left alone")
            continue
        if items:
            youtube.videos().update(part="status", body={"id": vid, "status": {"privacyStatus": "private", "selfDeclaredMadeForKids": False}}).execute()
        print(f"unscheduled the old {r['video_id']} ({vid})")
        log.remove(r)
        with sqlite3.connect(db) as con:   # a private video with 0 views would teach the learner nonsense
            con.execute("delete from videos where id = ?", (r["video_id"],))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--fresh", type=Path)
    a = ap.parse_args()
    from pipeline.upload import VIDEOS_LOG_PATH, _load_credentials
    now = datetime.now(timezone.utc)
    log = json.loads(VIDEOS_LOG_PATH.read_text(encoding="utf-8"))
    queue = json.loads(QUEUE.read_text(encoding="utf-8"))
    long = [{**e, "path": LONG.parent / e["file"]} for e in json.loads(LONG.read_text(encoding="utf-8"))] if LONG.exists() else []
    done = {r["video_id"] for r in log}
    fresh = None
    try:
        fresh = read_fresh(a.fresh) if a.fresh and a.fresh.exists() else None
    except (KeyError, ValueError) as exc:
        print(f"fresh video rejected: {exc}")
    if fresh:
        taken = {e.get("publish_at") for e in queue} | {r.get("scheduled_publish_at") for r in log}
        fresh["publish_at"] = next_slot(taken, now) if fresh["privacy"] == "public" else now.isoformat()
    waiting = candidates(fresh, queue, done) + [e for e in long if e["key"] not in done]
    room = MAX_PER_DAY - sum(datetime.fromisoformat(r["uploaded_at"]).date() == now.date() for r in log)
    todo = due(waiting, now)[:max(0, room)]
    last = max([e["publish_at"] for e in waiting if e.get("publish_at") and e not in long] + [r.get("scheduled_publish_at") or "" for r in log])
    print(f"waiting: {len(waiting)}, uploading now: {len(todo)}, last planned video: {last}")
    if last < (now + timedelta(hours=30)).isoformat():
        print("::warning::The stickman queue ends in less than 30 hours. Make new videos.")
    if not todo and not replaced(queue, log):
        return 0
    from googleapiclient.discovery import build
    from googleapiclient.http import MediaFileUpload
    youtube = build("youtube", "v3", credentials=_load_credentials())
    for e in todo:
        media = MediaFileUpload(str(e["path"]), mimetype="video/mp4", resumable=True)
        youtube_id = youtube.videos().insert(part="snippet,status", body=body(e), media_body=media).execute(num_retries=3)["id"]
        print(f"uploaded {e['key']} for {e['publish_at']}: https://youtu.be/{youtube_id}")
        log.append({"video_id": e["key"], "youtube_video_id": youtube_id, "uploaded_at": datetime.now(timezone.utc).isoformat(),
                    "template": e.get("template", "stickman"), "approach": None, "renderer": "stickman", "scheduled_publish_at": e["publish_at"]})
        VIDEOS_LOG_PATH.write_text(json.dumps(log, indent=2), encoding="utf-8")
        register(e, youtube_id)
        if e.get("thumbnail"):
            try:
                youtube.thumbnails().set(videoId=youtube_id, media_body=MediaFileUpload(str(LONG.parent / e["thumbnail"]))).execute()
                print("thumbnail set")
            except Exception as exc:   # the video matters more than its thumbnail
                print(f"::warning::thumbnail failed: {exc}")
        if e is fresh:
            keep_scene(a.fresh, e["slug"])
    unschedule(youtube, replaced(queue, log), log)
    VIDEOS_LOG_PATH.write_text(json.dumps(log, indent=2), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
