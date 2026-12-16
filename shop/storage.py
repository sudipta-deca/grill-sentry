import asyncio
import random


async def persist_claim(player_id: str, day: str) -> None:
    """Write the claim to the claims store (network round trip)."""
    await asyncio.sleep(random.uniform(0.02, 0.06))
