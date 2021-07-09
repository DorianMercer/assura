"""Loss ratio and combined ratio helpers."""
def loss_ratio(incurred_losses_cents, earned_premium_cents):
    if not earned_premium_cents:
        return 0.0
    return round(incurred_losses_cents / earned_premium_cents, 3)


def combined_ratio(loss_ratio_value, expense_ratio_value):
    return round(loss_ratio_value + expense_ratio_value, 3)


def expense_ratio(expenses_cents, earned_premium_cents):
    if not earned_premium_cents:
        return 0.0
    return round(expenses_cents / earned_premium_cents, 3)
