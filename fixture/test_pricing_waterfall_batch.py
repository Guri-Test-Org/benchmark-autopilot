import unittest
from pricing_waterfall_batch import tenant_batch


class BatchTest(unittest.TestCase):
    def test_first_occurrence(self):
        rows = [{"tenant": "alpha", "event_id": 1}, {"tenant": "alpha", "event_id": 1}]
        self.assertEqual(tenant_batch(rows, "alpha"), rows[:1])

    def test_other_tenant_does_not_suppress_first_match(self):
        other = {"tenant": "beta", "event_id": 1}
        first = {"tenant": "alpha", "event_id": 1, "amount": 10}
        duplicate = {"tenant": "alpha", "event_id": 1, "amount": 20}
        self.assertEqual(tenant_batch([other, first, duplicate], "alpha"), [first])

    def test_no_tenant_matches_returns_empty_batch(self):
        rows = [{"tenant": "beta", "event_id": 1}]
        self.assertEqual(tenant_batch(rows, "alpha"), [])
