from shop import inventory


def test_sync_current_schema():
    payload = {"schema_version": 2, "slots": [{"slot": 1, "item": "egg_fire"}]}
    assert inventory.sync("p1", payload) == {"player": "p1", "slots": 1}
