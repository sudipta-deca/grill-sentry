import pytest

from shop import inventory


def test_sync_current_schema():
    payload = {"schema_version": 2, "slots": [{"slot": 1, "item": "egg_fire"}]}
    assert inventory.sync("p1", payload) == {"player": "p1", "slots": 1}


def test_sync_v1_items_payload():
    payload = {"schema_version": 1, "items": ["egg_fire", "treat_pack"], "skin": "lava"}
    assert inventory.sync("p1", payload) == {"player": "p1", "slots": 2}
    assert inventory.INVENTORIES["p1"] == {1: "egg_fire", 2: "treat_pack"}


def test_sync_string_schema_version():
    payload = {"schema_version": "1", "items": ["egg_fire"]}
    assert inventory.sync("p1", payload) == {"player": "p1", "slots": 1}


@pytest.mark.parametrize(
    "payload",
    [
        {"schema_version": 2, "items": ["egg_fire"]},
        {"schema_version": 1},
        {"schema_version": 99, "slots": []},
        {"schema_version": "abc", "slots": []},
    ],
)
def test_sync_rejects_malformed_payload(payload):
    with pytest.raises(ValueError):
        inventory.sync("p1", payload)
