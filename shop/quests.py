import logging

import httpx

from shop import ledger, settings

logger = logging.getLogger("shop.quests")


class RewardGrantFailed(Exception):
    pass


async def complete_quest(player: dict, quest_id: str) -> dict:
    async with httpx.AsyncClient(base_url=settings.REWARDS_URL, timeout=5.0) as client:
        response = await client.post(
            "/grant", json={"player_id": player["id"], "quest_id": int(quest_id)}
        )
        try:
            response.raise_for_status()
        except httpx.HTTPStatusError as exc:
            raise RewardGrantFailed(
                f"rewards service returned {response.status_code} for quest {quest_id}"
            ) from exc
    reward = response.json()
    ledger.credit(player, reward["coins"], reason=f"quest:{quest_id}")
    player["gems"] += reward["gems"]
    logger.info("quest complete player=%s quest=%s", player["id"], quest_id)
    return {"quest": quest_id, "coins": player["coins"], "gems": player["gems"]}
