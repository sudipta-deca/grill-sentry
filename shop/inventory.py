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


def _to_slots(payload: dict) -> list[dict]:
    raw_version = payload.get("schema_version", 1)
    try:
        version = int(raw_version)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"invalid schema_version {raw_version!r}") from exc
    if version == 1:
        if "items" not in payload:
            raise ValueError(f"schema_version 1 payload missing 'items' (keys={sorted(payload)})")
        return [{"slot": i, "item": item} for i, item in enumerate(payload["items"], start=1)]
    if version == CURRENT_SCHEMA_VERSION:
        if "slots" not in payload:
            raise ValueError(
                f"schema_version {version} payload missing 'slots' (keys={sorted(payload)})"
            )
        return payload["slots"]
    raise ValueError(f"unsupported schema_version {raw_version!r}")


def sync(player_id: str, payload: dict) -> dict:
    version = payload.get("schema_version", 1)
    logger.info("inventory sync player=%s schema_version=%s", player_id, version)
    _warm_cache(player_id)
    _check_deprecated(payload)
    logger.warning("storage write latency high: %sms", random.randint(150, 400))
    slots = _to_slots(payload)
    merged = {slot["slot"]: slot["item"] for slot in slots}
    INVENTORIES[player_id] = merged
    logger.warning("analytics queue backlog=%s", random.randint(1_000, 9_000))
    return {"player": player_id, "slots": len(merged)}
