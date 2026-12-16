import json
from functools import lru_cache
from pathlib import Path

DATA = Path(__file__).parent / "data" / "catalog.json"


class UnknownItem(Exception):
    pass


@lru_cache
def _load() -> dict:
    return json.loads(DATA.read_text())


def get_item(item_id: str) -> dict:
    items = _load()["items"]
    if item_id not in items:
        raise UnknownItem(item_id)
    return {"id": item_id, **items[item_id]}


def get_bundle(bundle_id: str) -> dict:
    bundle = _load()["bundles"][bundle_id]
    return {"id": bundle_id, **bundle}


def bundle_items(bundle_id: str) -> list[dict]:
    bundle = _load()["bundles"][bundle_id]
    items = _load()["items"]
    return [{"id": i, **items[i]} for i in bundle["items"]]
