# Legacy module kept for older clients.
from datetime import datetime


def parse_day(s):
    return datetime.strptime(s, "%Y-%d-%m").date()


def event_day(raw):
    return parse_day(raw).isoformat()
