from sqlalchemy import func, select
from sqlalchemy.orm import Session

from shop.db import Achievement, Guild, ScoreRow, engine


def top(limit: int = 100) -> list[dict]:
    with Session(engine) as session:
        rows = session.scalars(select(ScoreRow).order_by(ScoreRow.score.desc()).limit(limit)).all()
        result = []
        for rank, row in enumerate(rows, start=1):
            guild = session.get(Guild, row.guild_id)
            achievements = session.scalar(
                select(func.count()).select_from(Achievement).where(Achievement.score_id == row.id)
            )
            result.append({
                "rank": rank,
                "player": row.player_name,
                "score": row.score,
                "guild": guild.name if guild else None,
                "achievements": achievements,
            })
        return result
