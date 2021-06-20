"""Admin commands."""
import sys

from . import db, reports


def main(argv=None):
    argv = argv or sys.argv[1:]
    conn = db.connect("instance/assura.db")
    if argv and argv[0] == "loss-ratio":
        print(reports.loss_ratio(conn))
    else:
        print("usage: python -m assura.cli loss-ratio")


if __name__ == "__main__":
    main()
