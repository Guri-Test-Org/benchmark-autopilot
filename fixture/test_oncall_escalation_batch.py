import unittest
from oncall_escalation_batch import tenant_batch


class BatchTest(unittest.TestCase):
    def test_first_occurrence(self):
        rows = [
            {"tenant": "alpha", "event_id": 1, "payload": "first"},
            {"tenant": "alpha", "event_id": 1, "payload": "duplicate"},
        ]
        self.assertEqual(tenant_batch(rows, "alpha"), rows[:1])

    def test_ignores_event_ids_from_other_tenants(self):
        rows = [
            {"tenant": "beta", "event_id": 2},
            {"tenant": "alpha", "event_id": 2},
            {"tenant": "alpha", "event_id": 1},
        ]
        self.assertEqual(tenant_batch(rows, "alpha"), rows[1:])

    def test_unmatched_tenant_gets_empty_batch(self):
        rows = [{"tenant": "alpha", "event_id": 1}]
        self.assertEqual(tenant_batch(rows, "beta"), [])
