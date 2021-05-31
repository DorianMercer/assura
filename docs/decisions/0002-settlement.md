# 0002 - Settlement waterfall order

## Status
Accepted

## Decision
Settle in the fixed order deductible -> coinsurance -> limit cap, in integer cents.

## Consequences
Matches standard P&C policy wording and is deterministic and auditable; coverage
terms can be overridden per policy in `policy_coverages`.
