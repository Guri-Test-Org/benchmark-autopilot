import unittest
from traffic_shift import alerts


class Contract(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(
            alerts([(0,10,1),(1,90,1)],8,10,500),
            [0],
        )

    def test_boundary(self):
        with self.assertRaises(ValueError):
            alerts([(1,1,2)],5,1,500)

    def test_regression(self):
        self.assertEqual(
            alerts([(1,20,10),(6,10,0)],5,10,500),
            [1],
        )

    def test_interaction(self):
        self.assertEqual(
            alerts([(1,10,6),(1,100,0)],3,10,1000),
            [],
        )

    def test_unseen(self):
        with self.assertRaises(ValueError):
            alerts([(1,10,-2)],3,5,10)

    def test_event_formats(self):
        from traffic_shift_formats import accepts
        for fmt in ("json", "csv", " NDJSON "):
            self.assertTrue(accepts(fmt))
        self.assertFalse(accepts("js"))

    def test_negative_count(self):
        with self.assertRaises(ValueError):
            alerts([(1, -1, 0)], 5, 1, 500)

    def test_alerts_once_per_group_including_final_group(self):
        self.assertEqual(
            alerts([(1, 5, 5), (1, 5, 5), (5, 5, 5), (5, 5, 5)], 5, 5, 500),
            [1, 5],
        )

    def test_bucket_strictly_inside_window_is_retained(self):
        self.assertEqual(
            alerts([(1, 20, 10), (5, 10, 0)], 5, 10, 500),
            [1, 5],
        )
