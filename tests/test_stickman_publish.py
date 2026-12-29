import json
import tempfile
import unittest
from pathlib import Path

from pipeline.state import get_video
from stickman.make import check_meta
from stickman.publish import QUEUE, body, candidates, read_fresh, register

META = {"slug": "new_story", "title": "A <b>title", "description": "d", "tags": ["a"], "traits": {"topic": "food"}}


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

    def test_registered_video_is_visible_to_the_learner(self):
        db = Path(tempfile.mkdtemp()) / "s.db"
        register({"key": "k", "title": "t", "description": "d", "traits": {"topic": "food"}}, "yt", db)
        self.assertEqual(json.loads(get_video("k", db)["style_json"])["traits"]["topic"], "food")

    def test_queue_files_exist(self):
        for e in json.loads(QUEUE.read_text()):
            self.assertTrue((QUEUE.parent / e["file"]).exists(), e["file"])
            self.assertLessEqual(len(e["title"]), 100)

    def test_meta_needs_two_independent_sources(self):
        script, timing = {"lines": ["a"] * 6}, {"dur": 26}
        one = {**META, "sources": ["https://a.com/1", "https://www.a.com/2"]}
        self.assertIn("needs 2 independent sources", check_meta(one, script, timing))
        self.assertEqual(check_meta({**META, "sources": ["https://a.com", "https://b.org"]}, script, timing), [])


if __name__ == "__main__":
    unittest.main()
