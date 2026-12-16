PROMO_DISCOUNT_PCT = {
    "none": 0,
    "spring": 15,
    "holiday": 12,
}


def discount_for(promo: str) -> int:
    return PROMO_DISCOUNT_PCT.get(promo, 0)
