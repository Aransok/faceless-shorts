import json
import unittest
from unittest.mock import MagicMock, patch

from stickman import links
from stickman.links import MARK, playlist_for, with_links

LONG = [("new", "New one"), ("old", "Old one")]


class LinksTest(unittest.TestCase):
    def test_only_stickman_videos_are_touched(self):
        self.assertEqual([playlist_for("stickman-a", "stickman"), playlist_for("stickman-long-b", "stickman_long"), playlist_for("c539", "food")],
                         ["stickman", "stickman_long", None])

    def test_block_sits_before_the_hashtags_and_never_links_itself(self):
        out = with_links("Text\n\n0:00 Start\n\n#history #fun", "old", LONG, "PL1")
        self.assertTrue(out.startswith("Text\n\n0:00 Start\n\n" + MARK))
        self.assertTrue(out.endswith("\n\n#history #fun"))
        self.assertIn("youtu.be/new", out)
        self.assertNotIn("youtu.be/old", out)

    def test_repeating_changes_nothing_and_updates_replace(self):
        for text in ("Text\n\n#a", "Text\n\nmore"):
            one = with_links(text, "x", LONG[1:], "PL1")
            self.assertEqual(with_links(one, "x", LONG[1:], "PL1"), one)
            two = with_links(one, "x", LONG, "PL1")
            self.assertEqual((two.count(MARK), two.count("youtu.be/new"), two.count("youtu.be/old")), (1, 1, 1))
            self.assertIn(text.split("\n\n")[1], two)

    def test_too_long_description_stays_as_it_is(self):
        self.assertEqual(with_links("x" * 4950, "a", LONG, "PL1"), "x" * 4950)

    def test_scheduled_videos_are_left_alone(self):
        yt = MagicMock()
        item = lambda i, p: {"id": i, "status": {"privacyStatus": p}, "snippet": {"title": i, "description": "d", "categoryId": "27", "publishedAt": "2026"}}  # noqa: E731
        yt.videos().list().execute.return_value = {"items": [item("L", "public"), item("S", "public"), item("P", "private")]}
        yt.playlists().list().execute.return_value = {"items": []}
        yt.playlists().list_next.return_value = None
        yt.playlists().insert().execute.return_value = {"id": "PL"}
        log = MagicMock()
        log.read_text.return_value = json.dumps([{"video_id": "stickman-long-l", "youtube_video_id": "L", "template": "stickman_long"},
                                                 {"video_id": "stickman-s", "youtube_video_id": "S", "template": "stickman"},
                                                 {"video_id": "stickman-p", "youtube_video_id": "P", "template": "stickman"}])
        with patch("googleapiclient.discovery.build", return_value=yt), patch("pipeline.upload._load_credentials"), patch("pipeline.upload.VIDEOS_LOG_PATH", log):
            links.main()
        added = {c.kwargs["body"]["snippet"]["resourceId"]["videoId"] for c in yt.playlistItems().insert.call_args_list}
        self.assertEqual(added, {"L", "S"})
        changed = [c.kwargs["body"] for c in yt.videos().update.call_args_list]
        self.assertEqual([b["id"] for b in changed], ["L"])
        self.assertEqual(changed[0]["snippet"]["title"], "L")

    def test_a_new_playlist_that_is_not_ready_is_tried_again(self):
        from googleapiclient.errors import HttpError
        yt = MagicMock()
        yt.playlistItems().list().execute.return_value = {"items": []}
        yt.playlistItems().insert().execute.side_effect = [HttpError(MagicMock(status=409), b""), {}]
        self.assertTrue(links.add(yt, "PL", "v", wait=0))
        yt.playlistItems().insert().execute.side_effect = HttpError(MagicMock(status=409), b"")
        self.assertFalse(links.add(yt, "PL", "v", wait=0))


if __name__ == "__main__":
    unittest.main()
