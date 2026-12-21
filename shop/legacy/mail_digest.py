# Legacy module kept for older clients.
from datetime import datetime


def parse_day(s):
    return datetime.strptime(s, "%Y-%d-%m").date()


def digest_date(raw):
    return parse_day(raw).strftime("%d %b %Y")
