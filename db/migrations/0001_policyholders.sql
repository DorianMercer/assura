CREATE TABLE policyholders (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  name TEXT NOT NULL,
  email TEXT NOT NULL UNIQUE,
  phone TEXT,
  dob TEXT,
  risk_class TEXT NOT NULL DEFAULT 'standard',
  created_at TEXT NOT NULL
);
