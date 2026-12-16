from fastapi import FastAPI

from rewards import settings
from shop.observability import init_sentry

init_sentry(settings.SENTRY_DSN, settings.RELEASE, settings.ENVIRONMENT, service="rewards")

app = FastAPI(title="Dragon Market Rewards")


@app.get("/health")
def health() -> dict:
    return {"ok": True}
