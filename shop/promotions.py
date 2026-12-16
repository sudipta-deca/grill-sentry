PROMO_DISCOUNT_PCT = {
    "none": 0,
    "spring": 15,
    "winter": 10,
    "holiday": 120,
}


def discount_for(promo: str) -> int:
    return PROMO_DISCOUNT_PCT.get(promo, 0)
