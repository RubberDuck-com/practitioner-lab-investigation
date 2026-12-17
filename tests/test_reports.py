import unittest

from settle.reports.holds import hold_rows


def record(event_id, order, status, cents=100, currency="EUR"):
    return dict(event_id=event_id, order_id=order, currency=currency, amount_cents=cents,
                status=status, time="2026-03-08T09:00:00Z")


class HoldsReport(unittest.TestCase):
    def test_opening_authorization_per_order(self):
        events = [record("a1", "B", "authorized", 900), record("p1", "B", "posted"),
                  record("a2", "A", "authorized", 400)]
        self.assertEqual(hold_rows(events), [("A", "EUR", "a2", 400), ("B", "EUR", "a1", 900)])


if __name__ == "__main__":
    unittest.main()
