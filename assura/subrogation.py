"""Net recovery from subrogation against a third party."""
def net_recovery(gross_recovery_cents, legal_costs_cents):
    return max(0, gross_recovery_cents - legal_costs_cents)
