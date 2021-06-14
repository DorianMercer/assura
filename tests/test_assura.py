from assura import db, services


def check(c, m):
    if not c:
        raise SystemExit("FAIL: " + m)


conn = db.connect()
ph = db.add_policyholder(conn, "Dana Lane", "dana@ins.test", risk_class="preferred")
auto = db.add_product(conn, "AUTO", "Auto policy", "auto", 100000)
collision = db.add_coverage(conn, auto, "Collision", 500000, deductible_cents=50000, coinsurance_pct=20)
db.add_risk_factor(conn, "young_driver", "Young driver", 1.5)
db.add_risk_factor(conn, "clean_record", "Clean record", 0.9)

pol = db.add_policy(conn, "POL-1001", ph, auto)
db.add_policy_coverage(conn, pol, collision, 500000, deductible_cents=50000, coinsurance_pct=20)
premium = services.bind_policy(conn, pol, ["young_driver", "clean_record"])
check(premium == int(round(100000 * 1.5 * 0.9)), "premium = base x risk multipliers")
check(db.get_policy(conn, pol)["status"] == "active", "policy bound active")

# claim under the limit: $2,000 - $500 deductible -> $1,500 x 80% = $1,200
c1 = db.add_claim(conn, "CLM-1", pol, 200000, description="fender bender")
services.open_review(conn, c1, 150000)
payout = services.settle(conn, c1, collision)
check(payout == 120000, "settlement waterfall (deductible + coinsurance)")
check(db.get_claim(conn, c1)["status"] == "settled", "claim settled")
# claim over the limit: capped at the coverage limit
c2 = db.add_claim(conn, "CLM-2", pol, 1000000)
payout2 = services.settle(conn, c2, collision)
check(payout2 == 500000, "payout capped at the coverage limit")

# a claim below the deductible pays nothing
c3 = db.add_claim(conn, "CLM-3", pol, 40000)
payout3 = services.settle(conn, c3, collision)
check(payout3 == 0, "claim under the deductible pays zero")
st = services.settle_amount(0, 500000, 50000, 20)
check(st == (0, 0), "zero claim settles to zero")

inv = services.issue_premium_invoice(conn, pol, "2021-Q1")
check(len(db.open_invoices(conn)) == 1, "premium invoice issued")
db.pay_invoice(conn, inv)
check(len(db.open_invoices(conn)) == 0, "invoice paid")

s = db.stats(conn)
check(s["policies"] == 1, "stats active policies")
check(s["open_claims"] == 0, "no open claims after settling")

print("all tests passed")
