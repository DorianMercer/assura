"""Flask UI (thin over the service layer)."""
from flask import Flask, render_template

from . import db

app = Flask(__name__)
DB = "instance/assura.db"


def conn():
    return db.connect(DB)


@app.route("/")
def dashboard():
    c = conn()
    ctx = dict(stats=db.stats(c), policies=db.policies_by_status(c, "active"))
    c.close()
    return render_template("dashboard.html", **ctx)


@app.route("/claims")
def claims():
    c = conn()
    cols = {s: db.claims_by_status(c, s) for s in ["reported", "under_review", "approved", "settled"]}
    c.close()
    return render_template("claims.html", cols=cols)


if __name__ == "__main__":
    app.run(debug=True)
