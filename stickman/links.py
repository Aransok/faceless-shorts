"""python -m stickman.links : connect the stickman videos that are already public, so one view leads to the next. Safe to repeat.

- playlist for the long videos and playlist for the Shorts
- "Watch next" links at the end of every long video's description (links in Shorts descriptions are not clickable)

The clickable "Related video" on a Short is not in YouTube's API. The scheduled Claude task sets it in YouTube Studio.
"""
from __future__ import annotations

import json
import time

PLAYLISTS = {
    "stickman_long": ("Weird History of Everyday Things", "How people did everyday things before we had the easy way. One question per video, told by a stickman."),
    "stickman": ("Weird True Stories in 30 Seconds", "Short true stories, told by a stickman."),
}
MARK = "Watch next:"


def playlist_for(video_id: str, template: str | None) -> str | None:
    if not video_id.startswith("stickman-"):
        return None
    return "stickman_long" if template == "stickman_long" else "stickman"


def with_links(description: str, me: str, long: list[tuple[str, str]], shorts_playlist: str) -> str:
    """The description with a fresh Watch next block. Hashtags stay last."""
    lines = description.split("\n")
    if MARK in lines:   # drop the old block: from the mark to the next empty line
        i = lines.index(MARK)
        j = next((k for k in range(i, len(lines)) if not lines[k].strip()), len(lines) - 1)
        lines = lines[:i] + lines[j + 1:]
    text = "\n".join(lines).rstrip()
    rest = [f"{title}: https://youtu.be/{vid}" for vid, title in long if vid != me][:3]
    block = "\n".join([MARK, *rest, f"Short stories: https://www.youtube.com/playlist?list={shorts_playlist}"])
    head, sep, last = text.rpartition("\n\n")
    out = f"{head}\n\n{block}\n\n{last}" if sep and last.startswith("#") else f"{text}\n\n{block}"
    return out if len(out.encode()) <= 5000 else description


def pages(request, call):
    while request is not None:
        got = request.execute()
        yield from got.get("items", [])
        request = call.list_next(request, got)


def add(youtube, playlist: str, vid: str, wait: float = 10) -> bool:
    """YouTube answers 409 for a while after a playlist was made or changed."""
    from googleapiclient.errors import HttpError
    for attempt in range(4):
        try:
            youtube.playlistItems().insert(part="snippet", body={"snippet": {
                "playlistId": playlist, "position": 0, "resourceId": {"kind": "youtube#video", "videoId": vid}}}).execute()
            return True
        except HttpError as exc:
            if exc.resp.status != 409:
                raise
            now = youtube.playlistItems().list(part="contentDetails", playlistId=playlist, videoId=vid).execute().get("items", [])
            if now:
                return True
            time.sleep(wait)
    return False


def main() -> None:
    from googleapiclient.discovery import build

    from pipeline.upload import VIDEOS_LOG_PATH, _load_credentials
    log = json.loads(VIDEOS_LOG_PATH.read_text(encoding="utf-8"))
    kind = {r["youtube_video_id"]: k for r in log if (k := playlist_for(r["video_id"], r.get("template")))}
    youtube = build("youtube", "v3", credentials=_load_credentials())
    ids, public = list(kind), []
    for i in range(0, len(ids), 50):
        public += [v for v in youtube.videos().list(part="snippet,status", id=",".join(ids[i:i + 50])).execute().get("items", [])
                   if v["status"]["privacyStatus"] == "public"]
    public.sort(key=lambda v: v["snippet"]["publishedAt"], reverse=True)   # newest first
    mine = {p["snippet"]["title"]: p["id"] for p in pages(youtube.playlists().list(part="snippet", mine=True, maxResults=50), youtube.playlists())}
    lists = {}
    for template, (title, text) in PLAYLISTS.items():
        videos = [v["id"] for v in public if kind[v["id"]] == template]
        if title not in mine:
            if not videos:
                continue
            mine[title] = youtube.playlists().insert(part="snippet,status", body={
                "snippet": {"title": title, "description": text}, "status": {"privacyStatus": "public"}}).execute()["id"]
            print(f"made the playlist {title}: {mine[title]}")
            inside = set()
        else:
            inside = {p["contentDetails"]["videoId"] for p in pages(
                youtube.playlistItems().list(part="contentDetails", playlistId=mine[title], maxResults=50), youtube.playlistItems())}
        lists[template] = mine[title]
        for vid in reversed(videos):   # oldest first, newest ends up on top
            if vid not in inside:
                ok = add(youtube, mine[title], vid)
                print(f"{vid} added to {title}" if ok else f"::warning::{vid} not in {title} yet, the next run tries again")
    long = [(v["id"], v["snippet"]["title"]) for v in public if kind[v["id"]] == "stickman_long"]
    if "stickman" not in lists:
        return
    for v in [v for v in public if kind[v["id"]] == "stickman_long"][:10]:
        s = v["snippet"]
        new = with_links(s["description"], v["id"], long, lists["stickman"])
        if new.strip() != s["description"].strip():
            keep = {k: s[k] for k in ("title", "tags", "categoryId", "defaultLanguage", "defaultAudioLanguage") if k in s}
            youtube.videos().update(part="snippet", body={"id": v["id"], "snippet": {**keep, "description": new}}).execute()
            print(f"{v['id']} got new Watch next links")


if __name__ == "__main__":
    main()
