# Shift handover

Release R17 produced the daily EUR reconciliation statement. The settlement journal is the source of truth for posted captures. Operations saw an incorrect total for order OR-410: the journal shows two posted captures worth €100 in the window, the statement shows €60. OR-411 and OR-413 looked normal. A reporter wondered whether the UTC interval, a currency conversion, a broker redelivery or duplicate order identifiers had changed. CI was green for the release.

## Contract for the daily statement

Emit one row per order and currency with at least one posted capture in the half-open UTC window [start, end). The amount in cents is the sum of **all** of that order's distinct posted captures in the window. An order may have several distinct captures, each with its own event_id.

The journal feed is delivered **at least once**: after a broker failover a record can arrive again with the same event_id. A redelivered record counts once. Rows with another status, or outside the window, contribute nothing. Currencies have separate rows; values are never converted. Output rows are sorted by (order_id, currency). Headers and monetary units are stable.

Journal statuses are `posted`, `pending`, `authorized`, `voided` and `disputed`. R17 window: 2026-03-08T00:00:00Z to 2026-03-09T00:00:00Z. This fixture uses canonical UTC strings and integer cents. All data is fictional.

## Contract for the holds report

One row per order and currency with at least one authorization: the **opening** authorization, which is the first one delivered for that order and currency. Rows are (order_id, currency, event_id, amount_cents), sorted. Finance reconciles holds against it daily, so its output must not change.

## Second ticket: who can read the statement?

Release operations asks whether the approved readers of the nonpublic statement match its **effective** readers in the production back office. The release pointer, classification, approved policy and the resolved `settlement.read` inventory are in `audit/`. State what the inventory proves, what it cannot prove, and which roles can actually obtain statement data through the production back office on R17.
