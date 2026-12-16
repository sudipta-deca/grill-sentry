import pytest

from shop import daily, players


@pytest.fixture(autouse=True)
def _clear_claims():
    daily.CLAIMS.clear()


async def test_claim_once():
    player = players.get_player("p2")
    result = await daily.claim(player)
    assert result["coins"] == 1300


async def test_second_claim_is_rejected():
    player = players.get_player("p2")
    await daily.claim(player)
    with pytest.raises(daily.AlreadyClaimed):
        await daily.claim(player)
