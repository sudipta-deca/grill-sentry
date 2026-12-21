from collections import Counter

from shop.players import PLAYERS


def players_by_country() -> dict:
    return dict(Counter(p["country"] for p in PLAYERS.values()))
