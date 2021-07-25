"""Attach document references (estimates, photos) to a claim for audit."""
_store = {}


def attach(claim_id, ref):
    _store.setdefault(claim_id, []).append(ref)
    return _store[claim_id]


def documents_for(claim_id):
    return _store.get(claim_id, [])
