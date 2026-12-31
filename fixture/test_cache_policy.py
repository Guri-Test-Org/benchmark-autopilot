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

    def test_malformed_lifetimes_fail_closed(self):
        for value in ('', '+10', '1_0', '١٠'):
            with self.subTest(value=value):
                self.assertEqual(remaining(f's-maxage=5, max-age={value}', 0), 0)

    def test_negative_age_does_not_extend_lifetime(self):
        self.assertEqual(remaining('max-age=100', -5), 100)

    def test_fractional_remaining_lifetime_rounds_down(self):
        self.assertEqual(remaining('max-age=100', 0.5), 99)
