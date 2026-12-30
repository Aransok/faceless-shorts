import unittest
from datetime import datetime, timezone

from stickman.long.enqueue import problems, slot


class LongTest(unittest.TestCase):
    META = {"title": "How Did It Work?", "description": "d", "chapters": [[1, "a"], [2, "b"], [3, "c"]],
            "sources": ["https://a.com", "https://b.com", "https://c.org", "https://d.net"]}
    SCRIPT = {"voice": "am_puck", "pitch": 1.0, "speed": 1.1, "lines": ["a."] * 4}
    TIMING = {"dur": 240, "lines": [[0, 5], [20, 30], [60, 70], [120, 130]]}

    def test_good_video_passes(self):
        self.assertEqual(problems(self.META, self.SCRIPT, self.TIMING), [])

    def test_short_or_thin_video_is_rejected(self):
        bad = " ".join(problems({**self.META, "sources": ["https://a.com", "https://www.a.com/2"]}, self.SCRIPT, {**self.TIMING, "dur": 100}))
        self.assertIn("length", bad)
        self.assertIn("4 independent sources", bad)

    def test_next_free_wednesday(self):
        now = datetime(2027, 1, 4, 3, tzinfo=timezone.utc)
        first = slot([], now)
        self.assertEqual(first, "2027-01-06T18:30:00+00:00")
        self.assertEqual(slot([first], now), "2027-01-13T18:30:00+00:00")

    def test_picker_prefers_our_narrator(self):
        import numpy as np
        from stickman.voicelab.pick import pitch, score
        t = np.arange(24000) / 24000
        self.assertAlmostEqual(pitch(.3 * np.sin(2 * np.pi * 110 * t) + .1 * np.sin(2 * np.pi * 220 * t), 24000), 110, delta=2)
        self.assertGreater(score(1, 110, 1), score(1, 180, 1))
        self.assertGreater(score(1, 110, 1), score(.7, 110, 1))

    def test_teaser_must_send_people_to_the_long_video(self):
        from stickman.long.teaser import problems as check, slot as day_after
        m, v = {"title": "t", "description": "d"}, {"voice": "am_puck", "pitch": 1.0, "speed": 1.12}
        self.assertEqual(check(m, {**v, "lines": ["a.", "The answer is in our full video. The link is right below."]}, 25), [])
        self.assertEqual(len(check(m, {**v, "lines": ["a.", "And then,"]}, 50)), 2)
        self.assertEqual(day_after("2027-01-06T18:30:00+00:00"), "2027-01-07T15:00:00+00:00")


if __name__ == "__main__":
    unittest.main()
