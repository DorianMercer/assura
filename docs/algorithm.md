# Claim settlement waterfall

A claim is settled in order: subtract the **deductible**, apply **coinsurance**
(the insurer pays `100 - coinsurance_pct`%), then **cap** at the coverage limit.

    deductible_applied = min(deductible, claim)
    after_deductible   = max(0, claim - deductible)
    after_coinsurance  = after_deductible * (100 - coinsurance_pct) / 100
    payout             = min(limit, after_coinsurance)

All amounts are integer cents. See `services.settle_amount`.
