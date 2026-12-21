import pytest
from fastapi import HTTPException

from rewards import grants


def test_reward_table_loaded():
    assert len(grants.TABLE) == 4


def test_grant_request_parses_quest_id():
    request = grants.GrantRequest(player_id="p1", quest_id="101")
    assert request.quest_id == 101


def test_reward_for_known_quest():
    reward = grants.reward_for(grants.GrantRequest(player_id="p1", quest_id=101))
    assert reward == {"player_id": "p1", "quest_id": 101, "coins": 200, "gems": 0}


def test_reward_for_unknown_quest_returns_404():
    with pytest.raises(HTTPException) as exc_info:
        grants.reward_for(grants.GrantRequest(player_id="p1", quest_id=999))
    assert exc_info.value.status_code == 404
