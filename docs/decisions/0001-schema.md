# 0001 - Normalised insurance schema

## Status
Accepted

## Decision
Model products, coverages, policies, risk factors, claims and settlements as
separate tables rather than a denormalised "policies_csv" blob.

## Consequences
Supports premium rating, the settlement waterfall and loss-ratio reporting; more
joins, handled in the repository layer.
