"""Standalone premium rating maths (no DB), used in quotes and what-if tooling."""
def rate(base_rate_cents, multipliers):
    total = base_rate_cents
    for m in multipliers:
        total *= m
    return int(round(total))


def with_discount(premium_cents, discount_pct):
    return int(round(premium_cents * (100 - discount_pct) / 100))
