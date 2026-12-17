"""What the scheduled R17 job and the back office call."""
from . import config
from .journal.loader import load_journal
from .pipeline.profiles import Profile, by_name
from .statement import statement_rows


def current_profile() -> Profile:
    return by_name(config.PROFILE)


def release_statement(events, start=config.WINDOW_START, end=config.WINDOW_END):
    return statement_rows(events, start, end, profile=current_profile())


def order_settlement(order_id, events=None):
    """One order's settled amounts in the release window, by currency."""
    if events is None:
        events = load_journal(config.journal_path())
    return {currency: cents for oid, currency, cents in release_statement(events) if oid == order_id}
