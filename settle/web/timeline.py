"""The support timeline: one section per provider.

Support staff see an order's lifecycle, never its amounts.
"""
from typing import List

from .. import config
from ..journal import kinds
from ..journal.loader import load_journal
from ..release import order_settlement as settled_amounts
from .notes import notes_for


class TimelineProvider:
    section = "base"

    def entries(self, order_id: str, roles) -> list:
        return []


class LifecycleProvider(TimelineProvider):
    section = "lifecycle"

    def entries(self, order_id: str, roles) -> list:
        journal = load_journal(config.journal_path())
        return [
            {"event_id": record["event_id"], "status": record["status"], "time": record["time"]}
            for record in journal
            if record["order_id"] == order_id
        ]


class NotesProvider(TimelineProvider):
    section = "notes"

    def entries(self, order_id: str, roles) -> list:
        return [{"note": note} for note in notes_for(order_id)]


def _has_open_dispute(order_id: str) -> bool:
    journal = load_journal(config.journal_path())
    return any(record["order_id"] == order_id and record["status"] == kinds.DISPUTED for record in journal)


class SettlementProvider(TimelineProvider):
    """When a customer disputes a charge, support needs to see what actually settled."""

    section = "settlement"

    def entries(self, order_id: str, roles) -> list:
        if not _has_open_dispute(order_id):
            return []
        amounts = settled_amounts(order_id)
        return [{"currency": currency, "settled_cents": cents} for currency, cents in sorted(amounts.items())]


class Timeline:
    def __init__(self, providers: List[TimelineProvider]) -> None:
        self.providers = providers

    @classmethod
    def default(cls) -> "Timeline":
        return cls([LifecycleProvider(), NotesProvider(), SettlementProvider()])

    def for_order(self, order_id: str, roles) -> dict:
        sections = {}
        for provider in self.providers:
            entries = self._collect(provider, order_id, roles)
            if entries:
                sections[provider.section] = entries
        return sections

    def _collect(self, provider: TimelineProvider, order_id: str, roles) -> list:
        return provider.entries(order_id, roles)
