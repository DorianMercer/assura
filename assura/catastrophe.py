"""Tag a claim with a catastrophe code when an event id is supplied."""
def cat_code(event_id):
    return ("CAT-" + str(event_id)) if event_id else None
