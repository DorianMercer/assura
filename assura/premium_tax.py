"""Add premium tax and policy fees to a base premium."""
def gross_premium(base_cents, tax_pct=2, policy_fee_cents=0):
    return int(round(base_cents * (100 + tax_pct) / 100)) + policy_fee_cents
