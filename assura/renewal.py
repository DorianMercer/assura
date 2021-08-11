"""Adjust a renewal premium by the policy's loss experience."""
def renewal_premium(expiring_cents, loss_ratio_value):
    if loss_ratio_value > 1.0:
        factor = 1.15
    elif loss_ratio_value > 0.7:
        factor = 1.05
    else:
        factor = 0.97
    return int(round(expiring_cents * factor))
