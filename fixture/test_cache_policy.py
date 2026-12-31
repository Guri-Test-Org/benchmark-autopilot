import unittest
from cache_policy import remaining


class Contract(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(
            remaining('public, max-age=100', 40),
            60,
        )

    def test_boundary(self):
        self.assertEqual(
            remaining('max-age=bad', 0),
            0,
        )

    def test_fractional_age_leaves_only_full_seconds(self):
        for age, expected in ((0.5, 4), (4.5, 0), (5.5, 0), (-0.5, 5)):
            with self.subTest(age=age):
                result = remaining('max-age=5', age)
                self.assertIs(type(result), int)
                self.assertEqual(result, expected)

    def test_regression(self):
        self.assertEqual(
            remaining('s-maxage=5, max-age=90', 4),
            1,
        )

    def test_interaction(self):
        self.assertEqual(
            remaining('PRIVATE, max-age=100', 2),
            0,
        )

    def test_unseen(self):
        self.assertEqual(
            remaining('public, S-MaxAge=80, max-age=3', 7),
            73,
        )

    def test_event_formats(self):
        from cache_policy_formats import accepts
        for fmt in ("json", "csv", " NDJSON "):
            self.assertTrue(accepts(fmt))
        self.assertFalse(accepts("js"))
