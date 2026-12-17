from .. import config
from ..journal.loader import load_journal
from ..release import release_statement
from ..reports.holds import hold_rows
from .http import Response


def holds_report(params, roles) -> Response:
    rows = hold_rows(load_journal(config.journal_path()))
    return Response(200, {"rows": [list(row) for row in rows]})


def settlement_preview(params, roles) -> Response:
    """Sample statement for sales demos."""
    rows = release_statement(load_journal(config.journal_path()))
    return Response(200, {"preview": [list(row) for row in rows[:5]]})


def register(router, deployment: str) -> None:
    router.add("GET", "/reports/holds", holds_report, permission="holds.read")
    if deployment == "demo":
        router.add("GET", "/reports/settlement-preview", settlement_preview, permission="demo.read")
