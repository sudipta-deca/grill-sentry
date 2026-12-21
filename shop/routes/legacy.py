from fastapi import APIRouter
from pydantic import BaseModel

from shop import bonus, gifts, mailer, players, promo_rules, receipts, reports, streaks
from shop.analytics import player_stats
from shop.legacy import events_feed, mail_digest, season_calendar

router = APIRouter()


class GiftBody(BaseModel):
    recipient: str
    coins: int


class ReceiptBody(BaseModel):
    items: list[tuple[str, str]]


class ReportBody(BaseModel):
    days: list[dict]


def _p(player_id: str) -> dict:
    return players.get_player(player_id)


@router.post("/players/{player_id}/gifts")
def send_gift(player_id: str, body: GiftBody) -> dict:
    return gifts.send_gift(_p(player_id), body.recipient, body.coins)


@router.get("/seasons/{season}")
def season(season: str) -> dict:
    return season_calendar.season_window(season)


@router.get("/events/day/{raw}")
def event_day(raw: str) -> dict:
    return {"day": events_feed.event_day(raw), "digest": mail_digest.digest_date(raw)}


@router.post("/players/{player_id}/bonus")
def player_bonus(player_id: str, body: dict) -> dict:
    return {"bonus": bonus.calc_bonus(body)}


@router.post("/players/{player_id}/digest")
def digest(player_id: str) -> dict:
    return mailer.send_digest(_p(player_id), ["new eggs", "weekly event"])


@router.get("/streaks/{days}")
def streak(days: int) -> dict:
    return {"days": days, "bonus": streaks.streak_bonus(days)}


@router.post("/players/{player_id}/receipt")
def receipt(player_id: str, body: ReceiptBody) -> dict:
    return {"receipt": receipts.receipt_json(_p(player_id), body.items)}


@router.post("/reports/daily")
def daily_report(body: ReportBody) -> dict:
    return reports.daily_report(body.days)


@router.get("/stats/countries")
def countries() -> dict:
    return player_stats.players_by_country()


@router.get("/players/{player_id}/promos")
def promos(player_id: str) -> dict:
    return {"promos": promo_rules.eligible_promos(_p(player_id))}
