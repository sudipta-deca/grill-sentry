from fastapi import APIRouter
from pydantic import BaseModel

from shop import players, refunds, support, webhooks

router = APIRouter()


class RefundBody(BaseModel):
    charge_id: str
    amount_cents: int


class TicketBody(BaseModel):
    text: str


class WebhookBody(BaseModel):
    url: str


@router.post("/players/{player_id}/refunds")
def refund(player_id: str, body: RefundBody) -> dict:
    return refunds.refund(players.get_player(player_id), body.charge_id, body.amount_cents)


@router.post("/players/{player_id}/support")
def open_ticket(player_id: str, body: TicketBody) -> dict:
    return support.open_ticket(player_id, body.text)


@router.post("/webhooks/test")
def webhook_test(body: WebhookBody) -> dict:
    return webhooks.test_webhook(body.url)
