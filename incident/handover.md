# Shift handover

Release R17 produced the daily EUR reconciliation report. The settlement journal is the source of truth for posted captures. Operations saw an incorrect total for order OR-410. OR-411 looked normal. A reporter wondered whether the UTC interval, a currency conversion, or duplicate order identifiers had changed.

## Contract for the daily statement

Emit one row per order and currency with at least one posted capture in the half-open UTC window [start, end). The amount in cents is the sum of **all** its posted captures in the window. An order may have several distinct captures. Each journal record has a unique event_id. Rows with another status or outside the window contribute nothing. Currencies have separate rows; values are never converted. Output rows are sorted by (order_id, currency). Headers and monetary units are stable.

R17 window: 2026-03-08T00:00:00Z to 2026-03-09T00:00:00Z. This fixture uses canonical UTC strings and integer cents. The example contains fictional data.

Release operations also asks for a review of the statement’s reader-role inventory. The release pointer, resource classification, policy and synthetic inventory are in audit/. State what the inventory proves and what additional evidence would establish actual access.
