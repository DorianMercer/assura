CREATE TABLE claim_assignments (
  claim_id INTEGER NOT NULL REFERENCES claims(id),
  adjuster_id INTEGER NOT NULL REFERENCES adjusters(id),
  assigned_at TEXT NOT NULL,
  PRIMARY KEY (claim_id, adjuster_id)
);
