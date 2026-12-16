from rewards import grants


def test_reward_table_loaded():
    assert len(grants.TABLE) == 4


def test_grant_request_parses_quest_id():
    request = grants.GrantRequest(player_id="p1", quest_id="101")
    assert request.quest_id == 101
