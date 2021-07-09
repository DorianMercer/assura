"""Bucket open claims by age for the desk view."""
def bucket(days_open):
    if days_open <= 7:
        return "0-7d"
    if days_open <= 30:
        return "8-30d"
    if days_open <= 90:
        return "31-90d"
    return "90d+"
