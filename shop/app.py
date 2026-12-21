import logging

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from shop import (
    daily,
    db,
    guilds,
    inventory,
    leaderboard,
    ledger,
    payments,
    players,
    purchases,
    quests,
    settings,
)
from shop.observability import init_sentry

init_sentry(settings.SENTRY_DSN, settings.RELEASE, settings.ENVIRONMENT, service="shop")

logger = logging.getLogger("shop.app")

app = FastAPI(title="Dragon Market Shop")
db.seed()


class NewPlayer(BaseModel):
    id: str
    name: str


def _player(player_id: str) -> dict:
    player = players.get_player(player_id)
    if player is None:
        raise HTTPException(status_code=404, detail="player not found")
    return player


@app.get("/health")
def health() -> dict:
    return {"ok": True}


@app.get("/version")
def version() -> dict:
    return {"release": settings.RELEASE, "environment": settings.ENVIRONMENT}


@app.post("/players")
def create_player(body: NewPlayer) -> dict:
    return players.create_player(body.id, body.name)


@app.get("/players/{player_id}/guild-banner")
def guild_banner(player_id: str) -> dict:
    return guilds.guild_banner(_player(player_id))


@app.post("/players/{player_id}/items/{item_id}")
def buy_item(player_id: str, item_id: str) -> dict:
    try:
        return purchases.buy_item(_player(player_id), item_id)
    except ledger.InsufficientFunds as exc:
        raise HTTPException(status_code=402, detail=str(exc)) from exc


@app.post("/players/{player_id}/bundles/{bundle_id}")
def buy_bundle(player_id: str, bundle_id: str) -> dict:
    try:
        return purchases.buy_bundle(_player(player_id), bundle_id)
    except ledger.InsufficientFunds as exc:
        raise HTTPException(status_code=402, detail=str(exc)) from exc


@app.post("/players/{player_id}/quests/{quest_id}/complete")
async def complete_quest(player_id: str, quest_id: str) -> dict:
    return await quests.complete_quest(_player(player_id), quest_id)


@app.post("/players/{player_id}/daily/claim")
async def claim_daily(player_id: str) -> dict:
    try:
        return await daily.claim(_player(player_id))
    except daily.AlreadyClaimed as exc:
        raise HTTPException(status_code=409, detail="already claimed today") from exc


@app.post("/players/{player_id}/checkout/{pack_id}")
async def checkout(player_id: str, pack_id: str) -> dict:
    try:
        return await payments.checkout(_player(player_id), pack_id)
    except payments.PaymentProviderUnavailable as exc:
        logger.exception("checkout failed player=%s pack=%s", player_id, pack_id)
        raise HTTPException(status_code=502, detail=str(exc)) from exc


@app.get("/leaderboard")
def get_leaderboard(limit: int = 100) -> list[dict]:
    return leaderboard.top(limit)


@app.post("/players/{player_id}/inventory/sync")
def sync_inventory(player_id: str, payload: dict) -> dict:
    _player(player_id)
    try:
        return inventory.sync(player_id, payload)
    except ValueError as exc:
        logger.warning(
            "rejected inventory sync player=%s keys=%s: %s", player_id, sorted(payload), exc
        )
        raise HTTPException(status_code=422, detail=str(exc)) from exc
