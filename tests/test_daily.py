import asyncio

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


async def test_concurrent_claims_credit_once():
    player = players.get_player("p2")
    coins_before = player["coins"]
    results = await asyncio.gather(
        *(daily.claim(player) for _ in range(7)), return_exceptions=True
    )
    successes = [r for r in results if not isinstance(r, BaseException)]
    rejected = [r for r in results if isinstance(r, daily.AlreadyClaimed)]
    assert len(successes) == 1
    assert len(rejected) == 6
    assert player["coins"] == coins_before + daily.DAILY_REWARD_COINS
