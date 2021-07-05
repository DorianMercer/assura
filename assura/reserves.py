"""Case-reserve estimate for an open claim from a simple severity model."""
def reserve(claim_amount_cents, expected_payout_ratio=0.7):
    return int(round(claim_amount_cents * expected_payout_ratio))


def ibnr(open_claim_count, average_severity_cents, dev_factor=1.15):
    # incurred-but-not-reported provision
    return int(round(open_claim_count * average_severity_cents * (dev_factor - 1)))
