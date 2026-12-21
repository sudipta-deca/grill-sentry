import base64
import pickle

from fastapi.testclient import TestClient

from shop.app import app

client = TestClient(app)


def test_search_players():
    rows = client.get("/search/players", params={"q": "player1"}).json()
    assert rows and all("player1" in r["player"] for r in rows)


def test_read_asset():
    assert "Ember" in client.get("/assets/crest_ember.txt").json()["content"]


def test_restore_save():
    blob = base64.b64encode(pickle.dumps({"eggs": 3, "gold": 10})).decode()
    assert client.post("/players/p1/save-state", json={"blob": blob}).json()["keys"] == ["eggs", "gold"]
