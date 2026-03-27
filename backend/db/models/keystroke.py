from sqlalchemy import Column, Integer, String, DateTime
from db.base import Base


class Keystroke(Base):
    __tablename__ = "keystrokes"

    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(String, index=True)
    key = Column(String(20))
    press_time = Column(DateTime, index=True)
    release_time = Column(DateTime, index=True)
