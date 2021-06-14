"""Underwriting & claims reports."""
from . import db


def loss_ratio(conn):
    paid = conn.execute("SELECT COALESCE(SUM(payout_cents),0) AS p FROM settlements").fetchone()["p"]
    premium = conn.execute("SELECT COALESCE(SUM(amount_cents),0) AS p FROM payments").fetchone()["p"]
    return round(paid / premium, 3) if premium else 0.0


def open_reserves(conn):
    row = conn.execute(
        "SELECT COALESCE(SUM(reserve_cents),0) AS r FROM claims "
        "WHERE status NOT IN ('settled','denied','closed')").fetchone()
    return int(row["r"])
