"""Opening authorization holds.

One row per order and currency with at least one authorization: the opening
authorization, which is the first one delivered. Rows are
(order_id, currency, event_id, amount_cents), sorted.
"""
from ..compat.dedupe import dedupe_by_event_id as opening_records
from ..journal import kinds


def hold_rows(events):
    authorizations = [record for record in events if record["status"] == kinds.AUTHORIZED]
    opening = opening_records(authorizations)
    return sorted(
        (record["order_id"], record["currency"], record["event_id"], record["amount_cents"])
        for record in opening
    )
