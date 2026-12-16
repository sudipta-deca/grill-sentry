from fastapi import FastAPI

from rewards import grants, provider, settings
from shop.observability import init_sentry

init_sentry(settings.SENTRY_DSN, settings.RELEASE, settings.ENVIRONMENT, service="rewards")

app = FastAPI(title="Dragon Market Rewards")


@app.get("/health")
def health() -> dict:
    return {"ok": True}


@app.post("/grant")
def grant(request: grants.GrantRequest) -> dict:
    return grants.reward_for(request)


@app.post("/provider/charge")
async def provider_charge(request: provider.ChargeRequest) -> dict:
    return await provider.charge(request)
