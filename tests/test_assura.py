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

print("all tests passed")
