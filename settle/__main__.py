import csv
import json
import sys
from pathlib import Path

from .statement import statement_rows


def main():
    source = Path(__file__).resolve().parents[1] / "incident" / "journal.json"
    events = json.loads(source.read_text(encoding="utf-8"))
    rows = statement_rows(events, "2026-03-08T00:00:00Z", "2026-03-09T00:00:00Z")
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["order_id", "currency", "amount_cents"])
    writer.writerows(rows)


if __name__ == "__main__":
    main()
