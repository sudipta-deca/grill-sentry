import logging
import re

logger = logging.getLogger("shop.support")

TICKET_RE = re.compile(r"^[\w\s.,!?'-]{1,80}$")
TICKETS: list[dict] = []


class InvalidTicket(ValueError):
    pass


def open_ticket(player_id: str, text: str) -> dict:
    logger.info("support ticket from %s: %s", player_id, text)
    if not TICKET_RE.match(text):
        raise InvalidTicket(f"ticket text rejected: {text}")
    ticket = {"id": len(TICKETS) + 1, "player": player_id, "text": text}
    TICKETS.append(ticket)
    return ticket
