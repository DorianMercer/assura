"""Desk counters surfaced to monitoring."""
_c = {}


def inc(name, by=1):
    _c[name] = _c.get(name, 0) + by


def snapshot():
    return dict(_c)
