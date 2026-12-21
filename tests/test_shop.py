from fastapi.testclient import TestClient

from shop import currency, pricing, promotions
from shop.app import app

client = TestClient(app)


def test_health():
    assert client.get("/health").json() == {"ok": True}


def test_guild_banner_for_guild_member():
    body = client.get("/players/p1/guild-banner").json()
    assert body["guild"] == "Ember Wings"
    assert body["banner"]["emblem"] == "flame"


def test_coins_to_minor():
    assert currency.to_minor(150, "coins") == 15_000


def test_apply_discount():
    assert pricing.apply_discount(10_000, 15) == 8_500


def test_buy_coin_item():
    body = client.post("/players/p1/items/egg_basic").json()
    assert body["charged_minor"] == 15_000
    assert body["coins"] == 4_850


def test_buy_spring_bundle():
    body = client.post("/players/p3/bundles/fire_starter").json()
    assert body["charged_minor"] == (32_000 + 90_000) * 85 // 100


def test_buy_holiday_bundle():
    body = client.post("/players/p3/bundles/holiday_hatch").json()
    assert body["charged_minor"] == (32_000 + 15_000 + 8_000) * 88 // 100


def test_promo_discounts_within_range():
    assert all(0 <= pct <= 100 for pct in promotions.PROMO_DISCOUNT_PCT.values())


def test_unknown_player_is_404():
    assert client.post("/players/nobody/items/egg_basic").status_code == 404
