"""Split an annual premium into n installments that sum back exactly (cents)."""
def installments(total_cents, n):
    if n < 1:
        raise ValueError("n must be >= 1")
    base = total_cents // n
    rem = total_cents - base * n
    return [base + (1 if i < rem else 0) for i in range(n)]
