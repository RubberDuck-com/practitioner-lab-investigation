from .pipeline.builder import build_pipeline
from .pipeline.profiles import UNIT, Profile
from .totals import settlement_totals

HEADER = ("order_id", "currency", "amount_cents")


def statement_rows(events, start, end, profile: Profile = UNIT):
    """Statement rows (order_id, currency, amount_cents), sorted by order and currency."""
    captures = build_pipeline(profile, start, end).run(list(events))
    totals = settlement_totals(captures)
    return [(order_id, currency, totals[order_id, currency]) for order_id, currency in sorted(totals)]
