"""python -m settle [statement | holds | get PATH --role ROLE ...]

statement (the default) prints the R17 statement the release job emits.
holds prints the opening-authorization report.
get calls one back-office route with the given roles and prints the response.
SETTLE_JOURNAL points every command at another journal capture.
"""
import argparse
import csv
import json
import sys

from . import config
from .journal.loader import load_journal
from .release import release_statement
from .reports.holds import hold_rows
from .statement import HEADER
from .web.app import handle


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="python -m settle")
    parser.add_argument("command", nargs="?", default="statement", choices=["statement", "holds", "get"])
    parser.add_argument("path", nargs="?")
    parser.add_argument("--role", action="append", default=[])
    parser.add_argument("--start", default=config.WINDOW_START)
    parser.add_argument("--end", default=config.WINDOW_END)
    args = parser.parse_args(argv)

    writer = csv.writer(sys.stdout, lineterminator="\n")
    if args.command == "statement":
        events = load_journal(config.journal_path())
        writer.writerow(HEADER)
        writer.writerows(release_statement(events, args.start, args.end))
    elif args.command == "holds":
        writer.writerow(("order_id", "currency", "event_id", "amount_cents"))
        writer.writerows(hold_rows(load_journal(config.journal_path())))
    else:
        if not args.path:
            parser.error("get needs a PATH")
        response = handle("GET", args.path, args.role)
        print(json.dumps({"status": response.status, "body": response.body}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
