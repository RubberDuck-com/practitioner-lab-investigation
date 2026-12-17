from .. import config
from ..journal.loader import load_journal
from ..release import release_statement
from ..statement import HEADER
from .http import Response


def settlement_export(params, roles) -> Response:
    rows = release_statement(load_journal(config.journal_path()))
    return Response(200, {"columns": list(HEADER), "rows": [list(row) for row in rows]})


def register(router) -> None:
    router.add("GET", "/exports/settlement", settlement_export, permission="settlement.read")
