import logging

from shop import catalog, ledger, pricing, promotions

logger = logging.getLogger("shop.purchases")


def buy_item(player: dict, item_id: str) -> dict:
    item = catalog.get_item(item_id)
    price_minor = pricing.item_price_minor(item)
    logger.info("buy item player=%s item=%s price_minor=%s", player["id"], item_id, price_minor)
    entry = ledger.charge(player, price_minor, reason=f"item:{item_id}")
    return {"item": item_id, "charged_minor": -entry["amount_minor"], "coins": player["coins"]}


def buy_bundle(player: dict, bundle_id: str) -> dict:
    bundle = catalog.get_bundle(bundle_id)
    items = catalog.bundle_items(bundle_id)
    discount = promotions.discount_for(bundle["promo"])
    price_minor = pricing.bundle_price_minor(items, discount)
    logger.info("buy bundle player=%s bundle=%s price_minor=%s", player["id"], bundle_id, price_minor)
    entry = ledger.charge(player, price_minor, reason=f"bundle:{bundle_id}")
    return {"bundle": bundle_id, "charged_minor": -entry["amount_minor"], "coins": player["coins"]}
