import unittest

from settle.statement import statement_rows


class ReleaseContract(unittest.TestCase):
    def event(self, order, t="2026-03-08T00:00:00Z", status="posted"):
        return dict(event_id=order, order_id=order, currency="EUR", amount_cents=200,
                    status=status, time=t)

    def test_orders_are_sorted(self):
        rows = statement_rows([self.event("B"), self.event("A")],
                              "2026-03-08T00:00:00Z", "2026-03-09T00:00:00Z")
        self.assertEqual(rows, [("A", "EUR", 200), ("B", "EUR", 200)])

    def test_pending_and_end_boundary(self):
        events = [self.event("A", status="pending"), self.event("B", "2026-03-09T00:00:00Z")]
        self.assertEqual(statement_rows(events, "2026-03-08T00:00:00Z", "2026-03-09T00:00:00Z"), [])
