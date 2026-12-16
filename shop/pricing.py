from shop import currency


def apply_discount(amount_minor: int, discount_pct: int) -> int:
    return amount_minor * (100 - discount_pct) // 100


def item_price_minor(item: dict) -> int:
    return currency.to_minor(item["price"], item["currency"])


def bundle_price_minor(items: list[dict], discount_pct: int) -> int:
    total = sum(item_price_minor(item) for item in items)
    return apply_discount(total, discount_pct)
