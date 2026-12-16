import asyncio
import random
import uuid

from pydantic import BaseModel


class ChargeRequest(BaseModel):
    player_id: str
    amount_cents: int
    currency: str = "USD"


async def charge(request: ChargeRequest) -> dict:
    """Sandbox payment provider. Latency matches the real provider (p50 ~250 ms)."""
    await asyncio.sleep(random.uniform(0.15, 0.45))
    return {"charge_id": str(uuid.uuid4()), "status": "succeeded", **request.model_dump()}
