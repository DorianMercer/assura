CREATE TABLE policies (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  policy_no TEXT NOT NULL UNIQUE,
  policyholder_id INTEGER NOT NULL REFERENCES policyholders(id),
  product_id INTEGER NOT NULL REFERENCES products(id),
  agent_id INTEGER REFERENCES agents(id),
  status TEXT NOT NULL DEFAULT 'quoted',
  premium_cents INTEGER NOT NULL DEFAULT 0,
  starts TEXT,
  ends TEXT,
  created_at TEXT NOT NULL
);
