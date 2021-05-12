CREATE TABLE coverages (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  product_id INTEGER NOT NULL REFERENCES products(id),
  name TEXT NOT NULL,
  limit_cents INTEGER NOT NULL,
  deductible_cents INTEGER NOT NULL DEFAULT 0,
  coinsurance_pct INTEGER NOT NULL DEFAULT 0
);
