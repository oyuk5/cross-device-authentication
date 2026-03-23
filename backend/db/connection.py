import os

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker


DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://user:password@localhost/database")

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db():
    """
    Get new database session.

    Yields:
        Session: New database session.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
