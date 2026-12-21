import unittest
from session_index_batch import tenant_batch


class BatchTest(unittest.TestCase):
    def test_first_occurrence(self):
        first = {"tenant": "alpha", "event_id": 1, "payload": "first"}
        later = {"tenant": "alpha", "event_id": 1, "payload": "later"}
        self.assertEqual(tenant_batch([first, later], "alpha"), [first])

    def test_foreign_row_does_not_claim_event_id(self):
        foreign = {"tenant": "beta", "event_id": 1}
        matching = {"tenant": "alpha", "event_id": 1}
        self.assertEqual(tenant_batch([foreign, matching], "alpha"), [matching])

    def test_no_matching_rows(self):
        rows = [{"tenant": "beta", "event_id": 1}]
        self.assertEqual(tenant_batch(rows, "alpha"), [])
