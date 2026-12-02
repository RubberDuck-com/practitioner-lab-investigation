from .selection import posted_in_window
from .totals import settlement_totals


def statement_rows(events, start, end):
    captures = posted_in_window(events, start, end)
    totals = settlement_totals(captures)
    return [
        (order_id, currency, totals[order_id, currency])
        for order_id, currency in sorted(totals)
    ]
