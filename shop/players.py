from copy import deepcopy

from shop.utils.validation import validate_player_name

_SEED = {
    "p1": {"id": "p1", "name": "Aria", "level": 12, "coins": 5000, "gems": 40, "country": "US",
           "guild": {"id": "g1", "name": "Ember Wings"}},
    "p2": {"id": "p2", "name": "Bram", "level": 7, "coins": 1200, "gems": 10, "country": "IN",
           "guild": {"id": "g2", "name": "Tide Callers"}},
    "p3": {"id": "p3", "name": "Cleo", "level": 21, "coins": 9800, "gems": 120, "country": "US",
           "guild": {"id": "g1", "name": "Ember Wings"}},
}

PLAYERS: dict[str, dict] = deepcopy(_SEED)


def reset() -> None:
    PLAYERS.clear()
    PLAYERS.update(deepcopy(_SEED))


def get_player(player_id: str) -> dict | None:
    return PLAYERS.get(player_id)


def create_player(player_id: str, name: str) -> dict:
    name = validate_player_name(name)
    player = {"id": player_id, "name": name, "level": 1, "coins": 500, "gems": 5, "guild": None}
    PLAYERS[player_id] = player
    return player


def join_guild(player_id: str, guild_id: str, guild_name: str) -> dict:
    player = PLAYERS[player_id]
    player["guild"] = {"id": guild_id, "name": guild_name}
    return player
