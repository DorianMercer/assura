"""Data access (repositories) over the migration-defined schema."""
import datetime
import os
import sqlite3
from typing import Dict, List, Optional


def _migrations_dir() -> str:
    here = os.path.dirname(os.path.abspath(__file__))
    for cand in (os.path.join(here, "db", "migrations"), os.path.join(here, "..", "db", "migrations")):
        if os.path.isdir(cand):
            return cand
    return os.path.join(here, "db", "migrations")


def connect(path: str = ":memory:") -> sqlite3.Connection:
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    mdir = _migrations_dir()
    for name in sorted(os.listdir(mdir)):
        if name.endswith(".sql"):
            with open(os.path.join(mdir, name)) as fh:
                conn.executescript(fh.read())
    conn.commit()
    return conn


def _now() -> str:
    return datetime.datetime.now().replace(microsecond=0).isoformat()



def add_policyholder(conn, name, email, phone=None, dob=None, risk_class="standard") -> int:
    cur = conn.execute(
        "INSERT INTO policyholders (name, email, phone, dob, risk_class, created_at) VALUES (?, ?, ?, ?, ?, ?)",
        (name, email, phone, dob, risk_class, _now()))
    conn.commit()
    return cur.lastrowid


def get_policyholder(conn, pid) -> Optional[Dict]:
    row = conn.execute("SELECT * FROM policyholders WHERE id = ?", (pid,)).fetchone()
    return dict(row) if row else None



def add_agent(conn, name, email=None, branch=None) -> int:
    cur = conn.execute("INSERT INTO agents (name, email, branch) VALUES (?, ?, ?)", (name, email, branch))
    conn.commit()
    return cur.lastrowid



def add_product(conn, code, name, line, base_rate_cents) -> int:
    cur = conn.execute("INSERT INTO products (code, name, line, base_rate_cents) VALUES (?, ?, ?, ?)",
                       (code, name, line, base_rate_cents))
    conn.commit()
    return cur.lastrowid


def get_product(conn, product_id) -> Optional[Dict]:
    row = conn.execute("SELECT * FROM products WHERE id = ?", (product_id,)).fetchone()
    return dict(row) if row else None



def add_coverage(conn, product_id, name, limit_cents, deductible_cents=0, coinsurance_pct=0) -> int:
    cur = conn.execute(
        "INSERT INTO coverages (product_id, name, limit_cents, deductible_cents, coinsurance_pct) VALUES (?, ?, ?, ?, ?)",
        (product_id, name, limit_cents, deductible_cents, coinsurance_pct))
    conn.commit()
    return cur.lastrowid


def get_coverage(conn, coverage_id) -> Optional[Dict]:
    row = conn.execute("SELECT * FROM coverages WHERE id = ?", (coverage_id,)).fetchone()
    return dict(row) if row else None



def add_policy(conn, policy_no, policyholder_id, product_id, agent_id=None) -> int:
    cur = conn.execute(
        "INSERT INTO policies (policy_no, policyholder_id, product_id, agent_id, created_at) VALUES (?, ?, ?, ?, ?)",
        (policy_no, policyholder_id, product_id, agent_id, _now()))
    conn.commit()
    return cur.lastrowid


def get_policy(conn, policy_id) -> Optional[Dict]:
    row = conn.execute("SELECT * FROM policies WHERE id = ?", (policy_id,)).fetchone()
    return dict(row) if row else None


def set_policy_premium(conn, policy_id, premium_cents) -> None:
    conn.execute("UPDATE policies SET premium_cents = ? WHERE id = ?", (premium_cents, policy_id))
    conn.commit()


def set_policy_status(conn, policy_id, status) -> None:
    conn.execute("UPDATE policies SET status = ? WHERE id = ?", (status, policy_id))
    conn.commit()


def policies_by_status(conn, status) -> List[Dict]:
    return [dict(r) for r in conn.execute("SELECT * FROM policies WHERE status = ? ORDER BY id DESC", (status,))]



def add_policy_coverage(conn, policy_id, coverage_id, limit_cents, deductible_cents=0, coinsurance_pct=0) -> int:
    cur = conn.execute(
        "INSERT INTO policy_coverages (policy_id, coverage_id, limit_cents, deductible_cents, coinsurance_pct) "
        "VALUES (?, ?, ?, ?, ?)", (policy_id, coverage_id, limit_cents, deductible_cents, coinsurance_pct))
    conn.commit()
    return cur.lastrowid


def policy_coverage(conn, policy_id, coverage_id) -> Optional[Dict]:
    row = conn.execute(
        "SELECT * FROM policy_coverages WHERE policy_id = ? AND coverage_id = ?", (policy_id, coverage_id)).fetchone()
    return dict(row) if row else None


def policy_coverages(conn, policy_id) -> List[Dict]:
    return [dict(r) for r in conn.execute("SELECT * FROM policy_coverages WHERE policy_id = ?", (policy_id,))]



def add_risk_factor(conn, code, name, multiplier=1.0) -> int:
    cur = conn.execute("INSERT INTO risk_factors (code, name, multiplier) VALUES (?, ?, ?)", (code, name, multiplier))
    conn.commit()
    return cur.lastrowid


def get_risk_factor(conn, code) -> Optional[Dict]:
    row = conn.execute("SELECT * FROM risk_factors WHERE code = ?", (code,)).fetchone()
    return dict(row) if row else None


def attach_risk_factor(conn, policy_id, risk_factor_id) -> None:
    conn.execute("INSERT OR IGNORE INTO policy_risk_factors (policy_id, risk_factor_id) VALUES (?, ?)",
                 (policy_id, risk_factor_id))
    conn.commit()


def policy_risk_factors(conn, policy_id) -> List[Dict]:
    rows = conn.execute(
        "SELECT rf.* FROM policy_risk_factors prf JOIN risk_factors rf ON prf.risk_factor_id = rf.id "
        "WHERE prf.policy_id = ?", (policy_id,))
    return [dict(r) for r in rows]



def log_event(conn, kind, detail="") -> None:
    conn.execute("INSERT INTO events (kind, detail, at) VALUES (?, ?, ?)", (kind, detail, _now()))
    conn.commit()



def add_claim(conn, claim_no, policy_id, amount_cents, incident_date=None, description=None) -> int:
    cur = conn.execute(
        "INSERT INTO claims (claim_no, policy_id, incident_date, reported_date, description, amount_cents) "
        "VALUES (?, ?, ?, ?, ?, ?)", (claim_no, policy_id, incident_date, _now(), description, amount_cents))
    conn.commit()
    return cur.lastrowid


def get_claim(conn, claim_id) -> Optional[Dict]:
    row = conn.execute("SELECT * FROM claims WHERE id = ?", (claim_id,)).fetchone()
    return dict(row) if row else None


def set_claim_status(conn, claim_id, status) -> None:
    conn.execute("UPDATE claims SET status = ? WHERE id = ?", (status, claim_id))
    conn.commit()


def set_claim_reserve(conn, claim_id, reserve_cents) -> None:
    conn.execute("UPDATE claims SET reserve_cents = ? WHERE id = ?", (reserve_cents, claim_id))
    conn.commit()


def claims_by_status(conn, status) -> List[Dict]:
    return [dict(r) for r in conn.execute("SELECT * FROM claims WHERE status = ? ORDER BY id DESC", (status,))]



def add_settlement(conn, claim_id, payout_cents, deductible_applied_cents) -> int:
    cur = conn.execute(
        "INSERT INTO settlements (claim_id, payout_cents, deductible_applied_cents, decided_at) VALUES (?, ?, ?, ?)",
        (claim_id, payout_cents, deductible_applied_cents, _now()))
    conn.commit()
    return cur.lastrowid


def claim_settlement(conn, claim_id) -> Optional[Dict]:
    row = conn.execute("SELECT * FROM settlements WHERE claim_id = ?", (claim_id,)).fetchone()
    return dict(row) if row else None



def add_adjuster(conn, name, email=None) -> int:
    cur = conn.execute("INSERT INTO adjusters (name, email) VALUES (?, ?)", (name, email))
    conn.commit()
    return cur.lastrowid


def assign_adjuster(conn, claim_id, adjuster_id) -> None:
    conn.execute("INSERT OR IGNORE INTO claim_assignments (claim_id, adjuster_id, assigned_at) VALUES (?, ?, ?)",
                 (claim_id, adjuster_id, _now()))
    conn.commit()



def add_invoice(conn, policy_id, period, amount_cents, due=None) -> int:
    cur = conn.execute(
        "INSERT INTO invoices (policy_id, period, amount_cents, due, created_at) VALUES (?, ?, ?, ?, ?)",
        (policy_id, period, amount_cents, due, _now()))
    conn.commit()
    return cur.lastrowid


def open_invoices(conn) -> List[Dict]:
    return [dict(r) for r in conn.execute("SELECT * FROM invoices WHERE status = 'open' ORDER BY id DESC")]


def pay_invoice(conn, invoice_id, method="card") -> None:
    inv = conn.execute("SELECT * FROM invoices WHERE id = ?", (invoice_id,)).fetchone()
    conn.execute("INSERT INTO payments (invoice_id, amount_cents, method, at) VALUES (?, ?, ?, ?)",
                 (invoice_id, inv["amount_cents"], method, _now()))
    conn.execute("UPDATE invoices SET status = 'paid' WHERE id = ?", (invoice_id,))
    conn.commit()



def stats(conn) -> Dict:
    def one(sql):
        return conn.execute(sql).fetchone()[0]
    return {
        "policies": one("SELECT COUNT(*) FROM policies WHERE status='active'"),
        "open_claims": one("SELECT COUNT(*) FROM claims WHERE status NOT IN ('settled','denied','closed')"),
        "reserves": one("SELECT COALESCE(SUM(reserve_cents),0) FROM claims WHERE status NOT IN ('settled','denied','closed')"),
        "premium_due": one("SELECT COALESCE(SUM(amount_cents),0) FROM invoices WHERE status='open'"),
    }
