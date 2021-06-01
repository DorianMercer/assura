CREATE TABLE settlements (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  claim_id INTEGER NOT NULL REFERENCES claims(id),
  payout_cents INTEGER NOT NULL,
  deductible_applied_cents INTEGER NOT NULL DEFAULT 0,
  decided_at TEXT NOT NULL
);
