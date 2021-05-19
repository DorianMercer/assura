CREATE TABLE policy_risk_factors (
  policy_id INTEGER NOT NULL REFERENCES policies(id),
  risk_factor_id INTEGER NOT NULL REFERENCES risk_factors(id),
  PRIMARY KEY (policy_id, risk_factor_id)
);
