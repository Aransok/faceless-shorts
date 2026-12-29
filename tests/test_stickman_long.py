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


if __name__ == "__main__":
    unittest.main()
