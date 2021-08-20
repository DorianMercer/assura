# Runbook

## A claim needs settling
Move it through `reported -> under_review` (sets a reserve) then `settle(claim,
coverage)` runs the waterfall and records the payout; the reserve is released.

## Premium looks wrong
Trace `policies.premium_cents` back to the product base rate and the attached
`policy_risk_factors`; `rating.rate` reproduces the maths without the DB.

## Year-end
`loss_ratio` over settlements vs premium payments; check `aging` buckets for stale
open claims.
