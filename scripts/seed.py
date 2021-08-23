import os
from assura import db, services

os.makedirs("instance", exist_ok=True)
conn = db.connect("instance/assura.db")
ph = db.add_policyholder(conn, "Dana Lane", "dana@ins.test")
auto = db.add_product(conn, "AUTO", "Auto policy", "auto", 100000)
db.add_coverage(conn, auto, "Collision", 500000, deductible_cents=50000, coinsurance_pct=20)
print("seeded instance/assura.db")
