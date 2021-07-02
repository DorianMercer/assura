"""Standalone premium rating maths (no DB), used in quotes and what-if tooling."""
def rate(base_rate_cents, multipliers):
    total = base_rate_cents
    for m in multipliers:
        total *= m
    return int(round(total))
