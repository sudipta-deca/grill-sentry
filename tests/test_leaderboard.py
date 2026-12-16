from shop import leaderboard


def test_leaderboard_is_sorted():
    rows = leaderboard.top(10)
    scores = [r["score"] for r in rows]
    assert scores == sorted(scores, reverse=True)
    assert rows[0]["rank"] == 1
