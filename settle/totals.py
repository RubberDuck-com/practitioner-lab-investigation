def settlement_totals(captures):
    """Sum amount_cents per (order_id, currency)."""
    totals = {}
    for capture in captures:
        key = (capture["order_id"], capture["currency"])
        totals[key] = totals.get(key, 0) + capture["amount_cents"]
    return totals
