"""Business rules: underwriting (premium rating), claims (settlement waterfall) and billing."""
from . import db


class TransitionError(Exception):
    pass


CLAIM_FLOW = ["reported", "under_review", "approved", "settled"]



def rate_premium(conn, product_id, risk_factor_codes):
    """Premium = product base rate x the product of attached risk-factor multipliers."""
    product = db.get_product(conn, product_id)
    if not product:
        raise ValueError("unknown product")
    multiplier = 1.0
    for code in risk_factor_codes:
        rf = db.get_risk_factor(conn, code)
        if rf:
            multiplier *= rf["multiplier"]
    return int(round(product["base_rate_cents"] * multiplier))


def bind_policy(conn, policy_id, risk_factor_codes):
    policy = db.get_policy(conn, policy_id)
    if not policy:
        raise ValueError("unknown policy")
    premium = rate_premium(conn, policy["product_id"], risk_factor_codes)
    db.set_policy_premium(conn, policy_id, premium)
    db.set_policy_status(conn, policy_id, "active")
    db.log_event(conn, "policy.bound", policy["policy_no"])
    return premium
