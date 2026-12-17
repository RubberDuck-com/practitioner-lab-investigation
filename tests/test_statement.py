import unittest

from settle.statement import statement_rows

START, END = "2026-03-08T00:00:00Z", "2026-03-09T00:00:00Z"


def capture(event_id, order, cents=200, currency="EUR", status="posted", time="2026-03-08T00:00:00Z"):
    return dict(event_id=event_id, order_id=order, currency=currency, amount_cents=cents,
                status=status, time=time)


class StatementContract(unittest.TestCase):
    def test_orders_are_sorted(self):
        rows = statement_rows([capture("e2", "B"), capture("e1", "A")], START, END)
        self.assertEqual(rows, [("A", "EUR", 200), ("B", "EUR", 200)])

    def test_pending_and_end_boundary_contribute_nothing(self):
        events = [capture("e1", "A", status="pending"), capture("e2", "B", time=END)]
        self.assertEqual(statement_rows(events, START, END), [])

    def test_currencies_are_separate_rows(self):
        events = [capture("e1", "A", 300, "GBP"), capture("e2", "A", 500, "EUR")]
        self.assertEqual(statement_rows(events, START, END), [("A", "EUR", 500), ("A", "GBP", 300)])


if __name__ == "__main__":
    unittest.main()
