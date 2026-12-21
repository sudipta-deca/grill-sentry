PROMO_DISCOUNT_PCT = {
    "none": 0,
    "spring": 15,
    "winter": 10,
    "holiday": 12,
}

for _promo, _pct in PROMO_DISCOUNT_PCT.items():
    if not 0 <= _pct <= 100:
        raise ValueError(f"promo {_promo!r} has invalid discount {_pct}%; must be 0-100")


def discount_for(promo: str) -> int:
    return PROMO_DISCOUNT_PCT.get(promo, 0)
