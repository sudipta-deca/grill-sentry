"""Currency helpers.

All prices are charged in coin minor units (1 coin = 100 minor units).
"""

MINOR_PER_COIN = 100
GEM_TO_COIN_RATE = 25


def gems_to_coins(gems: int) -> int:
    return gems * GEM_TO_COIN_RATE


def to_minor(amount: int, currency: str) -> int:
    if currency == "coins":
        return amount * MINOR_PER_COIN
    if currency == "gems":
        return gems_to_coins(amount) * MINOR_PER_COIN
    raise ValueError(f"unknown currency: {currency}")
