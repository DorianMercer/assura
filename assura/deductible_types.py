"""Resolve a deductible amount: flat cents, or a percentage of the claim."""
def resolve(claim_amount_cents, kind, value):
    if kind == "percent":
        return int(round(claim_amount_cents * value / 100))
    return int(value)
