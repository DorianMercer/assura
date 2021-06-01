CREATE TABLE claim_items (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  claim_id INTEGER NOT NULL REFERENCES claims(id),
  coverage_id INTEGER NOT NULL REFERENCES coverages(id),
  amount_cents INTEGER NOT NULL
);
