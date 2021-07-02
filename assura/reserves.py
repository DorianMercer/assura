"""Case-reserve estimate for an open claim from a simple severity model."""
def reserve(claim_amount_cents, expected_payout_ratio=0.7):
    return int(round(claim_amount_cents * expected_payout_ratio))
