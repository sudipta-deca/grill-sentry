# Dragon Market

Small demo backend for a mobile game economy. Two FastAPI services:

| Service | Port | What it does |
|---|---|---|
| `shop` | 8001 | Players, catalog, purchases, bundles, quests, daily rewards, checkout, leaderboard, inventory sync |
| `rewards` | 8002 | Quest reward grants and the sandbox payment provider |

## Run

```bash
pip install -e ".[dev]"
uvicorn rewards.app:app --port 8002 &
uvicorn shop.app:app --port 8001
```

Error monitoring is enabled when `SENTRY_DSN_SHOP` / `SENTRY_DSN_REWARDS` are set.
`APP_RELEASE` and `APP_ENV` set the release and environment.

## Test

```bash
pytest
ruff check .
```

## Endpoints (shop)

| Method | Path |
|---|---|
| GET | `/health`, `/version`, `/leaderboard` |
| POST | `/players` |
| GET | `/players/{id}/guild-banner` |
| POST | `/players/{id}/items/{item_id}` |
| POST | `/players/{id}/bundles/{bundle_id}` |
| POST | `/players/{id}/quests/{quest_id}/complete` |
| POST | `/players/{id}/daily/claim` |
| POST | `/players/{id}/checkout/{pack_id}` |
| POST | `/players/{id}/inventory/sync` |
