import unittest
from collections import Counter
from datetime import datetime, timedelta, timezone

from stickman.make import check_meta
from stickman.trial import END, SLOTS_UTC, START, STYLES, next_group, next_style, planned, todo, verdict

NOW = datetime(2027, 1, 9, 6, tzinfo=timezone.utc)


def group(style, values, sec=15):
    return {f"{style}{i}": {"style": style, "seconds": sec, "percent": p, "views": 100, "hours": 99} for i, p in enumerate(values)}


class TrialTest(unittest.TestCase):
    def test_the_week_is_balanced(self):
        slots = [(START + timedelta(days=d)).replace(hour=h) for d in range(7) for h in SLOTS_UTC]
        self.assertEqual(slots[-1], END)
        self.assertEqual(Counter(map(planned, slots)), {k: 7 for k in STYLES})
        for h in SLOTS_UTC:
            self.assertLessEqual(max(Counter(planned(s) for s in slots if s.hour == h).values()), 3)

    def test_no_winner_from_few_videos_or_from_noise(self):
        self.assertIsNone(verdict({**group("fast", [95] * 5), **group("normal", [50] * 7), **group("mystery", [50] * 7)}, NOW)["winner"])
        noise = [40, 55, 70, 48, 62, 51, 66]
        self.assertIsNone(verdict({**group("fast", noise), **group("normal", noise[::-1]), **group("mystery", noise)}, NOW)["winner"])

    def test_clear_winner_is_found_and_then_used(self):
        stats = {**group("fast", [50, 52, 49, 55, 51, 50, 53]), **group("normal", [51, 50, 52, 49, 48, 53, 50]), **group("mystery", [70, 74, 69, 77, 72, 71, 75])}
        self.assertEqual(verdict(stats, NOW)["winner"], "mystery")
        queue = [{"publish_at": f"2027-01-{d:02}T13:00:00+00:00"} for d in range(5, 10)]
        self.assertEqual(next_style(queue, stats, NOW), "mystery")

    def test_short_video_does_not_win_by_being_short(self):
        self.assertIsNone(verdict({**group("fast", [80, 82, 78, 81, 79, 80], 11.2), **group("normal", [60, 62, 58, 61, 59, 60], 15),
                                   **group("mystery", [60, 61, 59, 62, 58, 60], 15)}, NOW)["winner"])

    def test_fresh_numbers_do_not_count(self):
        stats = {**group("fast", [50] * 6), **group("normal", [50] * 6), **group("mystery", [90] * 6)}
        self.assertEqual(verdict(stats, NOW)["winner"], "mystery")
        self.assertIsNone(verdict({k: {**v, "hours": 20} for k, v in stats.items()}, NOW)["winner"])

    def test_three_a_day_until_the_week_is_full_then_one(self):
        q = [{"publish_at": "2027-01-03T17:00:00+00:00"}]
        self.assertEqual(todo(q, NOW - timedelta(days=10)), 3)
        self.assertEqual(todo([{"publish_at": "2027-01-06T17:00:00+00:00"}], NOW - timedelta(days=7)), 1)
        self.assertEqual(todo([{"publish_at": END.isoformat()}], NOW - timedelta(days=5)), 1)

    def test_topics(self):
        late = [{"publish_at": f"2027-01-0{d}T21:00:00+00:00", "traits": {"group": "everyday"}} for d in (6, 7)]
        self.assertEqual(next_group([{"publish_at": START.isoformat(), "traits": {"group": "story"}}]), "everyday")
        self.assertEqual(next_group(late), "story")

    def test_a_video_without_a_style_is_rejected(self):
        self.assertIn("traits.style", check_meta({"traits": {}}, {"lines": ["a."] * 6}, {"dur": 25})[0])


if __name__ == "__main__":
    unittest.main()
