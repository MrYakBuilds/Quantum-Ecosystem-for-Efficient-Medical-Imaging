import unittest
from review_split import inspect


class SplitTests(unittest.TestCase):
    def test_three_way(self):
        result = inspect([dict(subject_id="hidden", split=s) for s in
                          ["train", "train", "test", "validation"]])
        self.assertEqual(result["shared"], 1)
        self.assertEqual(result["next"], "resplit")
        self.assertNotIn("hidden", str(result))

    def test_clean(self):
        result = inspect([dict(subject_id=s, split=s) for s in ["train", "test"]])
        self.assertEqual(result["next"], "review")

    def test_invalid(self):
        for rows in [[], [{}], [dict(split="train", subject_id="x")]]:
            with self.assertRaises(ValueError):
                inspect(rows)
