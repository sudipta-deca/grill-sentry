import json
import logging
from pathlib import Path

from fastapi import HTTPException
from pydantic import BaseModel

logger = logging.getLogger("rewards.grants")

TABLE = {
    int(quest_id): reward
    for quest_id, reward in json.loads(
        (Path(__file__).parent / "data" / "quest_rewards.json").read_text()
    ).items()
}


class GrantRequest(BaseModel):
    player_id: str
    quest_id: int


def reward_for(request: GrantRequest) -> dict:
    reward = TABLE.get(request.quest_id)
    if reward is None:
        logger.warning(
            "unknown quest_id=%s for player=%s", request.quest_id, request.player_id
        )
        raise HTTPException(status_code=404, detail=f"unknown quest {request.quest_id}")
    return {"player_id": request.player_id, "quest_id": request.quest_id, **reward}
