import base64
import pickle

SAVES: dict[str, dict] = {}


def restore(player_id: str, blob: str) -> dict:
    state = pickle.loads(base64.b64decode(blob))
    SAVES[player_id] = state
    return {"player": player_id, "keys": sorted(state)}
