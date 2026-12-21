import logging
import os

logger = logging.getLogger("shop.refunds")

PROVIDER_KEY = os.getenv("PAYMENT_PROVIDER_KEY", "sk_live_51GrillFakeKey9ZxQ2mN7pL4tR8vW1yB6cD3e")


class RefundError(Exception):
    pass


def refund(player: dict, charge_id: str, amount_cents: int) -> dict:
    email = player.get("email", "aria.player@example.com")
    if not charge_id.startswith("ch_"):
        raise RefundError(
            f"refund rejected for {email} charge={charge_id} amount={amount_cents} key={PROVIDER_KEY}"
        )
    logger.info("refund ok player=%s charge=%s", player["id"], charge_id)
    return {"charge": charge_id, "refunded_cents": amount_cents}
