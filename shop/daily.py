import datetime as dt
import logging

from shop import ledger, storage

logger = logging.getLogger("shop.daily")

DAILY_REWARD_COINS = 100

CLAIMS: dict[tuple[str, str], int] = {}


class AlreadyClaimed(Exception):
    pass


class DuplicateRewardError(Exception):
    pass


def today() -> str:
    return dt.datetime.now(dt.timezone.utc).date().isoformat()


async def claim(player: dict) -> dict:
    key = (player["id"], today())
    if CLAIMS.get(key):
        raise AlreadyClaimed(player["id"])
    # Reserve before awaiting so concurrent requests see the claim.
    CLAIMS[key] = CLAIMS.get(key, 0) + 1
    try:
        await storage.persist_claim(player["id"], key[1])
    except BaseException:
        CLAIMS.pop(key, None)
        raise
    ledger.credit(player, DAILY_REWARD_COINS, reason="daily")
    if CLAIMS[key] > 1:
        raise DuplicateRewardError(
            f"daily reward credited {CLAIMS[key]} times for player {player['id']} on {key[1]}"
        )
    logger.info("daily claimed player=%s day=%s", player["id"], key[1])
    return {"day": key[1], "coins": player["coins"]}
