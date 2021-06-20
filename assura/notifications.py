"""Policyholder notifications for claim milestones (independent of the web)."""
from . import db


MILESTONES = {"claim.under_review": "Your claim is under review.",
              "claim.settled": "Your claim has been settled.",
              "claim.denied": "A decision has been made on your claim."}


def messages_for(conn, claim_id):
    out = []
    rows = conn.execute("SELECT * FROM events WHERE kind LIKE 'claim.%' ORDER BY id")
    for ev in rows:
        if ev["kind"] in MILESTONES:
            out.append({"at": ev["at"], "message": MILESTONES[ev["kind"]]})
    return out
