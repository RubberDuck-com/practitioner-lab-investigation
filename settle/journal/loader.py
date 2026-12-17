"""Load a journal capture.

The settlement feed is delivered at least once: after a broker failover a
record can arrive again with the same event_id. Loading keeps every delivered
record; de-duplication is a pipeline concern.
"""
import json
from pathlib import Path

REQUIRED_FIELDS = ("event_id", "order_id", "currency", "amount_cents", "status", "time")


def load_journal(path) -> list:
    records = json.loads(Path(path).read_text(encoding="utf-8"))
    for index, record in enumerate(records):
        missing = [field for field in REQUIRED_FIELDS if field not in record]
        if missing:
            raise ValueError(f"journal record {index} is missing {', '.join(missing)}")
    return records
