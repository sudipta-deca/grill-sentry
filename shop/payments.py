import json
import logging
from pathlib import Path

import httpx

from shop import settings

logger = logging.getLogger("shop.payments")

GEM_PACKS = json.loads((Path(__file__).parent / "data" / "gem_packs.json").read_text())


class PaymentProviderUnavailable(Exception):
    pass


async def checkout(player: dict, pack_id: str) -> dict:
    pack = GEM_PACKS[pack_id]
    payload = {"player_id": player["id"], "amount_cents": pack["price_cents"]}
    try:
        async with httpx.AsyncClient(
            base_url=settings.PAYMENT_PROVIDER_URL, timeout=settings.PAYMENT_TIMEOUT_SECONDS
        ) as client:
            response = await client.post("/charge", json=payload)
            response.raise_for_status()
    except httpx.TimeoutException as exc:
        raise PaymentProviderUnavailable(f"payment provider timed out for pack {pack_id}") from exc
    player["gems"] += pack["gems"]
    logger.info("checkout player=%s pack=%s", player["id"], pack_id)
    return {"pack": pack_id, "charge": response.json()["charge_id"], "gems": player["gems"]}
