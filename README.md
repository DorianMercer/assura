# assura

A property & casualty insurance platform: rate and bind policies (risk-factor
premium rating), bill premiums, and process claims through a settlement waterfall
(deductible -> coinsurance -> coverage-limit cap).

## Stack
Python 3 (typed), Flask, SQLite. A 17-table schema is applied via per-table
migrations (`db/migrations/`). Layered:

```
assura/
  db.py         repositories
  services.py   underwriting, claims (settlement), billing
  reports.py    loss-ratio and reserves reports
  web.py        Flask routes (policies, claims pipeline, claim detail)
  cli.py        admin commands
db/migrations/  schema
tests/          unit + integration tests
```

## Run

    pip install -e .
    python scripts/seed.py
    python -m assura.web

## Test

    python tests/run.py
