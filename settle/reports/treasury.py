"""EUR-equivalent totals for the treasury dashboard. Indicative only, never a statement."""
from ..fx import to_eur_cents
from ..journal import kinds
from ..totals import settlement_totals


def eur_equivalent(events):
    posted = [record for record in events if record["status"] == kinds.POSTED]
    totals = settlement_totals(posted)
    return sum(to_eur_cents(cents, currency) for (_, currency), cents in totals.items())
