"""Refund on cancellation: pro-rata, or short-rate (a penalty) for insured-requested."""
def prorata_refund(annual_cents, days_remaining, term_days=365):
    return int(round(annual_cents * max(0, days_remaining) / term_days))


def shortrate_refund(annual_cents, days_remaining, term_days=365, penalty_pct=10):
    base = prorata_refund(annual_cents, days_remaining, term_days)
    return int(round(base * (100 - penalty_pct) / 100))
