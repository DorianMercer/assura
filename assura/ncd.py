"""No-claims discount tiers by consecutive claim-free years."""
TIERS = [(5, 50), (4, 40), (3, 30), (2, 20), (1, 10)]


def discount_pct(claim_free_years):
    for years, pct in TIERS:
        if claim_free_years >= years:
            return pct
    return 0
