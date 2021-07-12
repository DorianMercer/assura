"""A coarse fraud-flag score from a few heuristics."""
def score(signals):
    weights = {"late_report": 2, "no_police_report": 2, "recent_policy": 3, "prior_claims": 1}
    return sum(weights.get(s, 0) for s in signals)


def is_suspicious(signals, threshold=4):
    return score(signals) >= threshold


def reasons(signals):
    weights = {"late_report": 2, "no_police_report": 2, "recent_policy": 3, "prior_claims": 1}
    return [s for s in signals if weights.get(s, 0) > 0]
