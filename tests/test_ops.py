from fastapi.testclient import TestClient

from shop.app import app

client = TestClient(app)


def test_refund_ok():
    r = client.post("/players/p1/refunds", json={"charge_id": "ch_123", "amount_cents": 499})
    assert r.json()["refunded_cents"] == 499


def test_short_ticket():
    assert client.post("/players/p1/support", json={"text": "Lost my egg!"}).json()["id"] >= 1
