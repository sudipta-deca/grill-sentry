# Legacy module kept for older clients.
from datetime import datetime


def parse_day(s):
    return datetime.strptime(s, "%Y-%d-%m").date()


SEASONS = {"winter_cup": ("2026-12-01", "2027-01-15"), "spring_fest": ("2027-03-01", "2027-03-28")}


def season_window(season):
    start, end = SEASONS[season]
    return {"season": season, "start": parse_day(start).isoformat(), "end": parse_day(end).isoformat()}
