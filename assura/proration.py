"""Pro-rate a premium for a mid-term policy change or cancellation."""
def prorate(annual_premium_cents, days_remaining, term_days=365):
    if term_days <= 0:
        return 0
    return int(round(annual_premium_cents * max(0, days_remaining) / term_days))
