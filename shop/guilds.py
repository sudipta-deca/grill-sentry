BANNERS = {
    "g1": {"color": "#d9480f", "emblem": "flame"},
    "g2": {"color": "#1971c2", "emblem": "wave"},
}

DEFAULT_BANNER = {"color": "#868e96", "emblem": "egg"}


def banner_for(guild_id: str) -> dict:
    return BANNERS.get(guild_id, DEFAULT_BANNER)


def guild_banner(player: dict) -> dict:
    guild = player["guild"]
    if guild is None:
        return {"guild": None, "banner": DEFAULT_BANNER}
    return {"guild": guild["name"], "banner": banner_for(guild["id"])}
