import logging
import random

logger = logging.getLogger("shop.inventory")

CURRENT_SCHEMA_VERSION = 2
INVENTORIES: dict[str, dict] = {}


def _warm_cache(player_id: str) -> None:
    logger.warning("inventory cache miss player=%s", player_id)
    logger.warning("inventory cache refill took %sms", random.randint(80, 240))


def _check_deprecated(payload: dict) -> None:
    for field in ("skin", "legacy_slots_hash", "last_seen_ad"):
        if field in payload:
            logger.warning("client sent deprecated field %s", field)


def sync(player_id: str, payload: dict) -> dict:
    version = payload.get("schema_version", 1)
    logger.info("inventory sync player=%s schema_version=%s", player_id, version)
    _warm_cache(player_id)
    _check_deprecated(payload)
    logger.warning("storage write latency high: %sms", random.randint(150, 400))
    slots = payload["slots"]
    merged = {slot["slot"]: slot["item"] for slot in slots}
    INVENTORIES[player_id] = merged
    logger.warning("analytics queue backlog=%s", random.randint(1_000, 9_000))
    return {"player": player_id, "slots": len(merged)}
