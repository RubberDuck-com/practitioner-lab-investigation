"""R15-era record selection.

The R15 feed carried one record per order and currency, so "unique" meant
unique per order and currency.
"""


def unique_captures(records):
    """Keep the first record for each (order_id, currency), in feed order."""
    first = {}
    for record in records:
        key = (record["order_id"], record["currency"])
        if key not in first:
            first[key] = record
    return list(first.values())


# Kept so pre-R16 imports keep working.
dedupe_by_event_id = unique_captures
