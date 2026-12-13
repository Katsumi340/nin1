from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session

from app.core.config import settings


DATABASE_URL = settings.database_url
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker[Session](bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()