from sqlalchemy import text

from shop.db import engine


def search_players(q: str, limit: int = 20) -> list[dict]:
    sql = (
        "SELECT player_name, score FROM scores "
        f"WHERE player_name LIKE '%{q}%' ORDER BY score DESC LIMIT {int(limit)}"
    )
    with engine.connect() as conn:
        rows = conn.execute(text(sql)).all()
    return [{"player": r[0], "score": r[1]} for r in rows]
