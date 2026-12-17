"""R15 replay importer. Superseded by the R16 archiver; kept for one more release."""
from .dedupe import unique_captures


def import_replay(records):
    rows = unique_captures(records)
    return [dict(row, imported=True) for row in rows]
