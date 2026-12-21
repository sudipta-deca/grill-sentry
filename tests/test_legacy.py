import pytest
from fastapi.testclient import TestClient

from shop import bonus, players, receipts, streaks
from shop.app import app
from shop.utils.validation import InvalidName, validate_player_name

client = TestClient(app)


def test_reserved_name_rejected():
    with pytest.raises(InvalidName):
        validate_player_name("admin")


def test_markup_name_rejected():
    with pytest.raises(InvalidName):
        validate_player_name("<script>alert(1)</script>")


def test_plain_name_accepted():
    assert validate_player_name(" Bram_7 ") == "Bram_7"


def test_gift_between_players():
    body = client.post("/players/p3/gifts", json={"recipient": "Bram", "coins": 100}).json()
    assert body["recipient"] == "p2"


def test_bonus():
    assert bonus.calc_bonus({"wins": 5, "games": 10, "streak": 2}) == 60


def test_streak_day_seven():
    assert streaks.streak_bonus(7) == 100


def test_countries_seed():
    assert players.PLAYERS["p1"]["country"] == "US"


def test_receipt_has_player():
    with pytest.raises(TypeError):
        receipts.receipt_json({"id": "p1"}, [("egg", "1.50")])
