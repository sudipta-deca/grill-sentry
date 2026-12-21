from fastapi import APIRouter
from pydantic import BaseModel

from shop import assets_store, savestate, search

router = APIRouter()


class SaveBody(BaseModel):
    blob: str


@router.get("/search/players")
def search_players(q: str) -> list[dict]:
    return search.search_players(q)


@router.get("/assets/{name:path}")
def get_asset(name: str) -> dict:
    return {"name": name, "content": assets_store.read_asset(name)}


@router.post("/players/{player_id}/save-state")
def restore_save(player_id: str, body: SaveBody) -> dict:
    return savestate.restore(player_id, body.blob)
