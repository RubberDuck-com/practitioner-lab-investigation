def settlement_totals(captures):
    by_order = {}
    for capture in captures:
        key = (capture["order_id"], capture["currency"])
        if key not in by_order:
            by_order[key] = capture["amount_cents"]
    return by_order
