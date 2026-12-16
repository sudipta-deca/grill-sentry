import json
from pathlib import Path

from pydantic import BaseModel

TABLE = json.loads((Path(__file__).parent / "data" / "quest_rewards.json").read_text())


class GrantRequest(BaseModel):
    player_id: str
    quest_id: int


def reward_for(request: GrantRequest) -> dict:
    reward = TABLE[request.quest_id]
    return {"player_id": request.player_id, "quest_id": request.quest_id, **reward}
