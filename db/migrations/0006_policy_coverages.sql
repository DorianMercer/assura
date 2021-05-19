CREATE TABLE policy_coverages (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  policy_id INTEGER NOT NULL REFERENCES policies(id),
  coverage_id INTEGER NOT NULL REFERENCES coverages(id),
  limit_cents INTEGER NOT NULL,
  deductible_cents INTEGER NOT NULL DEFAULT 0,
  coinsurance_pct INTEGER NOT NULL DEFAULT 0
);
