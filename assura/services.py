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



def settle_amount(claim_amount, limit, deductible, coinsurance_pct):
    """The settlement waterfall, in cents:

    after the deductible, the insurer pays (100 - coinsurance)% of the remainder,
    capped at the coverage limit. Returns (payout, deductible_applied).
    """
    deductible_applied = min(deductible, claim_amount)
    after_deductible = max(0, claim_amount - deductible)
    after_coinsurance = int(after_deductible * (100 - coinsurance_pct) / 100)  # insurer's share, then cap
    payout = min(limit, after_coinsurance)
    return payout, deductible_applied


def open_review(conn, claim_id, reserve_cents):
    db.set_claim_status(conn, claim_id, "under_review")
    db.set_claim_reserve(conn, claim_id, reserve_cents)
    db.log_event(conn, "claim.under_review", "claim %d" % claim_id)


def settle(conn, claim_id, coverage_id):
    claim = db.get_claim(conn, claim_id)
    if not claim:
        raise ValueError("unknown claim")
    cov = db.policy_coverage(conn, claim["policy_id"], coverage_id)
    if not cov:
        raise ValueError("coverage not on policy")
    payout, ded = settle_amount(claim["amount_cents"], cov["limit_cents"],
                                cov["deductible_cents"], cov["coinsurance_pct"])
    db.add_settlement(conn, claim_id, payout, ded)
    db.set_claim_status(conn, claim_id, "settled")
    db.set_claim_reserve(conn, claim_id, 0)
    db.log_event(conn, "claim.settled", "payout %d" % payout)
    return payout


def deny(conn, claim_id, reason=""):
    db.set_claim_status(conn, claim_id, "denied")
    db.set_claim_reserve(conn, claim_id, 0)
    db.log_event(conn, "claim.denied", reason)



def issue_premium_invoice(conn, policy_id, period):
    policy = db.get_policy(conn, policy_id)
    if not policy:
        raise ValueError("unknown policy")
    if policy["status"] != "active":
        raise TransitionError("policy is not active")
    return db.add_invoice(conn, policy_id, period, policy["premium_cents"])


def auto_bind_on_quote(conn, policy_id):
    # experiment: bind a policy the moment it is quoted, skipping review
    return bind_policy(conn, policy_id, [])
