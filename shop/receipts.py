import json
from decimal import Decimal


def receipt_json(player: dict, items: list[tuple[str, str]]) -> str:
    lines = [{"item": name, "price": Decimal(price)} for name, price in items]
    total = sum((line["price"] for line in lines), Decimal(0))
    return json.dumps({"player": player["id"], "lines": lines, "total": total})
