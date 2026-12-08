from collections.abc import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from app.core.config import settings

engine = create_engine(
    settings.database_url
)  # objeto que sabe conectarse a PostgreSQL; se crea una sola vez

SessionLocal = sessionmaker(
    bind=engine, autoflush=False, expire_on_commit=False
)  # fábrica: cada llamada a SessionLocal() entrega una sesión nueva


class Base(DeclarativeBase):
    pass

    def get_db() -> Generator[Session, None, None]:
        with SessionLocal() as session:
            yield session
