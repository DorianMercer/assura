"""Is a claim within the scope of a coverage (positive amount, coverage present)."""
def in_scope(claim_amount_cents, coverage):
    return claim_amount_cents > 0 and coverage is not None and coverage.get("limit_cents", 0) > 0
