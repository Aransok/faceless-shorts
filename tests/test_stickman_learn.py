import random
import unittest

from stickman.learn import line_drops, relative_scores, score_traits


def rows(n, boost, seed=1):
    rnd = random.Random(seed)
    out = []
    for i in range(n):
        food = rnd.random() < 0.5
        out.append({"template": "food" if food else "facts", "title": "x", "renderer": None, "style_json": None,
                    "views": int(200 * rnd.lognormvariate(0, 1.0) * (boost if food else 1))})
    return out


class LearnTest(unittest.TestCase):
    def test_finds_a_real_effect(self):
        food = next(r for r in score_traits(rows(300, 2.0)) if r["value"] == "food")
        self.assertTrue(food["sure"])
        self.assertGreater(food["effect"], 1.3)

    def test_pure_noise_rarely_becomes_a_rule(self):
        wrong = sum(any(r["sure"] for r in score_traits(rows(300, 1.0, s))) for s in range(40))
        self.assertLessEqual(wrong, 8)

    def test_three_lucky_videos_are_ignored(self):
        data = rows(60, 1.0)
        for r in data[:3]:
            r["renderer"], r["views"] = "lucky", 90000
        self.assertNotIn("lucky", [r["value"] for r in score_traits(data)])

    def test_channel_wide_drop_does_not_matter(self):
        rel = relative_scores([{"views": 1000}] * 50 + [{"views": 50}] * 50)
        self.assertAlmostEqual(rel[5], 0)
        self.assertAlmostEqual(rel[95], 0)

    def test_line_drops_points_at_the_bad_line(self):
        curve = [{"elapsed_fraction": 0, "audience_watch_ratio": 1.0}, {"elapsed_fraction": .5, "audience_watch_ratio": .9}, {"elapsed_fraction": .6, "audience_watch_ratio": .5}, {"elapsed_fraction": 1, "audience_watch_ratio": .48}]
        d = line_drops(curve, [[0, 5], [5, 6], [6, 10]], 10)
        self.assertEqual(max(range(3), key=d.__getitem__), 1)


if __name__ == "__main__":
    unittest.main()
