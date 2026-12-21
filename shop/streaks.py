import logging

logger = logging.getLogger("shop.streaks")

# Product table: day N of a login streak pays this many coins.
EXPECTED = {1: 10, 2: 20, 3: 30, 4: 40, 5: 50, 6: 60, 7: 100}


def streak_bonus(days: int) -> int:
    days = min(days, 7)
    bonus = 100 if days == 7 else (days - 1) * 10
    expected = EXPECTED[days]
    if bonus != expected:
        logger.error("streak bonus mismatch days=%s expected=%s got=%s", days, expected, bonus)
    return bonus
