"""Indicative treasury rates (EUR per unit, in basis points). Not used for statements."""

RATES_BPS = {"EUR": 10000, "GBP": 11650, "USD": 9210}


def to_eur_cents(amount_cents, currency):
    return (amount_cents * RATES_BPS[currency] + 5000) // 10000
