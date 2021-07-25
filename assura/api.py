"""A framework-agnostic JSON surface over the repositories."""
from . import db


def policy(conn, policy_id):
    p = db.get_policy(conn, policy_id)
    if not p:
        return {"error": "not found"}, 404
    return {"policy_no": p["policy_no"], "status": p["status"], "premium_cents": p["premium_cents"]}, 200


def claim(conn, claim_id):
    c = db.get_claim(conn, claim_id)
    if not c:
        return {"error": "not found"}, 404
    return {"claim_no": c["claim_no"], "status": c["status"], "amount_cents": c["amount_cents"]}, 200
