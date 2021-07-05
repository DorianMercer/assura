"""A small library of standard risk-factor multipliers."""
FACTORS = {
    "young_driver": 1.5, "senior_driver": 1.2, "clean_record": 0.9,
    "multi_policy": 0.85, "high_risk_area": 1.3, "garaged": 0.95,
}
def multiplier(code):
    return FACTORS.get(code, 1.0)
