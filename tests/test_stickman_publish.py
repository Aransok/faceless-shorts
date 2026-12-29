import json
import tempfile
import unittest
from unittest.mock import MagicMock
from pathlib import Path

from pipeline.state import get_video
from stickman.make import check_meta
from datetime import datetime, timezone

from stickman.learn import leave_md
from stickman.publish import LONG, QUEUE, body, candidates, due, next_slot, read_fresh, register, replaced, status, unschedule

NOW = datetime(2026, 12, 30, 5, tzinfo=timezone.utc)

META = {"slug": "new_story", "title": "A <b>title", "description": "d", "tags": ["a"], "traits": {"topic": "food", "style": "normal", "group": "everyday"}}


class PublishTest(unittest.TestCase):
    def folder(self, **over):
        d = Path(tempfile.mkdtemp())
        (d / "meta.json").write_text(json.dumps({**META, **over}))
        (d / "video.mp4").write_bytes(b"x")
        return d

    def test_fresh_goes_first_then_queue_in_order(self):
        fresh = read_fresh(self.folder())
        got = candidates(fresh, [{"key": "a", "file": "a.mp4"}, {"key": "b", "file": "b.mp4"}], {"a"})
        self.assertEqual([e["key"] for e in got], ["stickman-new_story", "b"])

    def test_generated_videos_are_private_unless_told_otherwise(self):
        self.assertEqual(body(read_fresh(self.folder()))["status"]["privacyStatus"], "private")

    def test_slug_cannot_escape_the_folder(self):
        with self.assertRaises(ValueError):
            read_fresh(self.folder(slug="../../evil"))

    def test_no_delivery_is_not_an_error(self):
        self.assertIsNone(read_fresh(Path(tempfile.mkdtemp())))

    def test_long_videos_are_a_template_of_their_own(self):
        db = Path(tempfile.mkdtemp()) / "s.db"
        register({"key": "l", "title": "t", "description": "d", "template": "stickman_long"}, "yt", db)
        self.assertEqual(get_video("l", db)["template"], "stickman_long")

    def test_long_queue_is_complete(self):
        for e in json.loads(LONG.read_text()):
            self.assertTrue((LONG.parent / e["thumbnail"]).stat().st_size < 2_000_000)
            self.assertNotIn("#shorts", (e["title"] + e["description"]).lower())
            self.assertGreater(datetime.fromisoformat(e["publish_at"]).year, 2025)

    def test_registered_video_is_visible_to_the_learner(self):
        db = Path(tempfile.mkdtemp()) / "s.db"
        register({"key": "k", "title": "t", "description": "d", "traits": {"topic": "food"}}, "yt", db)
        self.assertEqual(json.loads(get_video("k", db)["style_json"])["traits"]["topic"], "food")

    def test_only_videos_due_soon_are_uploaded_soonest_first(self):
        q = [{"key": k, "publish_at": t} for k, t in (("late", "2027-01-05T13:00:00+00:00"), ("b", "2026-12-30T17:00:00+00:00"), ("a", "2026-12-30T13:00:00+00:00"))]
        self.assertEqual([e["key"] for e in due(q, NOW)], ["a", "b"])

    def test_fresh_video_is_uploaded_even_when_its_slot_is_far_away(self):
        far = {**read_fresh(self.folder()), "publish_at": "2027-01-09T13:00:00+00:00"}
        self.assertEqual(due([far], NOW), [far])

    def test_future_video_is_scheduled_and_a_missed_one_goes_public(self):
        s = status({"publish_at": "2026-12-30T13:00:00+00:00"}, NOW)
        self.assertEqual((s["privacyStatus"], s["publishAt"]), ("private", "2026-12-30T13:00:00Z"))
        self.assertEqual(status({"publish_at": "2026-12-29T13:00:00+00:00"}, NOW)["privacyStatus"], "public")

    def test_next_slot_skips_taken_ones(self):
        self.assertEqual(next_slot({"2026-12-30T13:00:00+00:00"}, NOW), "2026-12-30T17:00:00+00:00")

    def test_old_version_comes_off_only_when_the_new_one_is_up(self):
        q = [{"key": "a2", "replaces": "A"}, {"key": "b2", "replaces": "B"}, {"key": "c2", "replaces": "C", "pull_now": True}]
        log = [{"video_id": k, "youtube_video_id": y} for k, y in (("a", "A"), ("b", "B"), ("c", "C"), ("a2", "A2"))]
        self.assertEqual([r["video_id"] for r in replaced(q, log)], ["a", "c"])

    def test_unschedule_leaves_public_videos_alone(self):
        db = Path(tempfile.mkdtemp()) / "s.db"
        for k in ("a", "b"):
            register({"key": k, "title": "t", "description": "d"}, k.upper(), db)
        yt = MagicMock()
        yt.videos().list().execute.side_effect = [{"items": [{"status": {"privacyStatus": p}}]} for p in ("private", "public")]
        log = [{"video_id": k, "youtube_video_id": k.upper()} for k in ("a", "b")]
        unschedule(yt, list(log), log, db)
        self.assertEqual([r["video_id"] for r in log], ["b"])
        self.assertIsNone(get_video("a", db))
        self.assertNotIn("publishAt", yt.videos().update.call_args.kwargs["body"]["status"])

    def test_worst_line_comes_first(self):
        md = leave_md({"k": {"lines": [[.5, "intro"], [.1, "fine"], [.3, "boring"]]}})
        self.assertIn("boring", md[0])
        self.assertNotIn("intro", " ".join(md))

    def test_no_two_videos_share_a_slot(self):
        at = [e["publish_at"] for e in json.loads(QUEUE.read_text()) if e.get("publish_at")]
        self.assertEqual(len(at), len(set(at)))

    def test_queue_files_exist(self):
        from pipeline.upload import VIDEOS_LOG_PATH
        done = {r["video_id"] for r in json.loads(VIDEOS_LOG_PATH.read_text())}  # published files may be deleted
        for e in (x for x in json.loads(QUEUE.read_text()) if x["key"] not in done):
            self.assertTrue((QUEUE.parent / e["file"]).exists(), e["file"])
            self.assertLessEqual(len(e["title"]), 100)

    def test_meta_needs_two_independent_sources(self):
        script, timing = {"lines": ["a."] * 6}, {"dur": 26}
        one = {**META, "sources": ["https://a.com/1", "https://www.a.com/2"]}
        self.assertIn("needs 2 independent sources", check_meta(one, script, timing))
        self.assertEqual(check_meta({**META, "sources": ["https://a.com", "https://b.org"]}, script, timing), [])
        self.assertIn("wrong voice", " ".join(check_meta(one, {**script, "voice": "bm_george"}, timing)))
        self.assertIn("last line is not a finished sentence", check_meta(one, {"lines": ["a."] * 5 + ["But yes,"]}, timing))


if __name__ == "__main__":
    unittest.main()
