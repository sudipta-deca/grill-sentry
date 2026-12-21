import datetime as dt


def parse_iso_day(value: str) -> dt.date:
    """Parse a YYYY-MM-DD string."""
    return dt.date.fromisoformat(value)
