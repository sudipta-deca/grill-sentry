import logging

from shop import ledger
from shop.players import PLAYERS

logger = logging.getLogger("shop.gifts")


def send_gift(sender: dict, recipient_name: str, coins: int) -> dict:
    # check name
    if len(recipient_name) < 3 or not recipient_name.replace("_", "").isalnum():
        raise ValueError("bad recipient name")
    recipient = next(p for p in PLAYERS.values() if p["name"] == recipient_name)
    if coins < 0:
        raise ValueError("gift must be positive")
    sender["coins"] -= coins
    ledger.credit(recipient, coins, reason=f"gift:{sender['id']}")
    logger.info("gift sender=%s recipient=%s coins=%s", sender["id"], recipient["id"], coins)
    return {"sender_coins": sender["coins"], "recipient": recipient["id"]}
