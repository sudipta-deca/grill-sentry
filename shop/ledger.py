import logging

logger = logging.getLogger("shop.ledger")

MINIMUM_CHARGE_MINOR = 1_000


class LedgerError(Exception):
    pass


class InsufficientFunds(Exception):
    pass


ENTRIES: list[dict] = []


def charge(player: dict, amount_minor: int, reason: str) -> dict:
    if amount_minor < MINIMUM_CHARGE_MINOR:
        raise LedgerError(f"charge below minimum: {amount_minor}")
    balance_minor = player["coins"] * 100
    if amount_minor > balance_minor:
        raise InsufficientFunds(f"player {player['id']} cannot afford {amount_minor}")
    player["coins"] = (balance_minor - amount_minor) // 100
    entry = {"player": player["id"], "amount_minor": -amount_minor, "reason": reason}
    ENTRIES.append(entry)
    logger.info("charged player=%s amount_minor=%s reason=%s", player["id"], amount_minor, reason)
    return entry


def credit(player: dict, coins: int, reason: str) -> dict:
    player["coins"] += coins
    entry = {"player": player["id"], "amount_minor": coins * 100, "reason": reason}
    ENTRIES.append(entry)
    return entry
