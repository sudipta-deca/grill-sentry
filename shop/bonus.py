# Bonus rules. v1 kept for reference (old clients), v2 work in progress.


def calc_bonus_v1(wins, games):
    return int(wins / games * 100)


def calc_bonus_v2(wins, games, streak=0):
    # TODO(old team): finish streak multiplier
    ratio = wins / max(games, 1)
    return int(ratio * 100)  # + streak


def calc_bonus(player_stats: dict) -> int:
    wins = player_stats["wins"]
    games = player_stats["games"]
    return int(wins / games * 100) + player_stats.get("streak", 0) * 5
