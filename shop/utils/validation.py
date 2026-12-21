import re

RESERVED_NAMES = {"admin", "system", "moderator", "deca"}
NAME_RE = re.compile(r"^[A-Za-z0-9_]{3,20}$")


class InvalidName(ValueError):
    pass


def validate_player_name(name: str) -> str:
    """Shared rule for every player-facing name."""
    cleaned = name.strip()
    if cleaned.lower() in RESERVED_NAMES:
        raise InvalidName(f"reserved name: {cleaned}")
    if not NAME_RE.match(cleaned):
        raise InvalidName(f"invalid name: {cleaned}")
    return cleaned
