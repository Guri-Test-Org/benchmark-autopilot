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

    def test_malformed_lifetime_fails_closed(self):
        for value in ('', '+100', '1_00', '１２'):
            with self.subTest(value=value):
                self.assertEqual(remaining(f's-maxage=90, max-age={value}', 0), 0)

    def test_negative_age_is_treated_as_zero(self):
        self.assertEqual(remaining('max-age=100', -5), 100)
        self.assertEqual(remaining('', -5), 0)

    def test_zero_shared_lifetime_takes_precedence(self):
        for header in ('s-maxage=0, max-age=90', 'max-age=90, s-maxage=0'):
            with self.subTest(header=header):
                self.assertEqual(remaining(header, 0), 0)
