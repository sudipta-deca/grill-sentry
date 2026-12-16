import random

from sqlalchemy import Column, ForeignKey, Integer, String, create_engine, select
from sqlalchemy.orm import DeclarativeBase, Session

from shop import settings

engine = create_engine(settings.DB_URL, connect_args={"check_same_thread": False})


class Base(DeclarativeBase):
    pass


class Guild(Base):
    __tablename__ = "guilds"
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)


class ScoreRow(Base):
    __tablename__ = "scores"
    id = Column(Integer, primary_key=True)
    player_name = Column(String, nullable=False)
    score = Column(Integer, nullable=False)
    guild_id = Column(Integer, ForeignKey("guilds.id"))


class Achievement(Base):
    __tablename__ = "achievements"
    id = Column(Integer, primary_key=True)
    score_id = Column(Integer, nullable=False)
    code = Column(String, nullable=False)


def seed(players: int = 400, achievements_per_player: int = 150) -> None:
    Base.metadata.create_all(engine)
    with Session(engine) as session:
        if session.scalar(select(ScoreRow.id).limit(1)) is not None:
            return
        rng = random.Random(7)
        guilds = [Guild(id=i, name=f"Guild {i}") for i in range(1, 41)]
        session.add_all(guilds)
        for i in range(1, players + 1):
            session.add(ScoreRow(id=i, player_name=f"player{i}", score=rng.randint(0, 100_000),
                                 guild_id=rng.randint(1, 40)))
        session.flush()
        session.add_all(
            Achievement(score_id=i, code=f"ach_{j}")
            for i in range(1, players + 1)
            for j in range(rng.randint(1, achievements_per_player))
        )
        session.commit()
