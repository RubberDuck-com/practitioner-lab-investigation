"""Event-level de-duplication for the at-least-once journal feed."""


def dedupe_by_event_id(records):
    """Drop redelivered records: keep the first record for each event_id, in feed order."""
    seen = set()
    unique = []
    for record in records:
        if record["event_id"] in seen:
            continue
        seen.add(record["event_id"])
        unique.append(record)
    return unique
