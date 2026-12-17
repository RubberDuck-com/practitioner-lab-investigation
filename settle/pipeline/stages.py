"""Stages shared by the statement and backfill pipelines."""
from ..compat.dedupe import dedupe_by_event_id  # re-exported for the builder
from ..journal import kinds


def posted_only(records):
    return [record for record in records if record["status"] == kinds.POSTED]


def in_window(start, end):
    """Half-open UTC window [start, end) on canonical ISO strings."""

    def window_stage(records):
        return [record for record in records if start <= record["time"] < end]

    return window_stage


__all__ = ["dedupe_by_event_id", "in_window", "posted_only"]
