from sqlalchemy import Column, Integer, String, Float, DateTime
from db.base import Base


class MouseMovement(Base):
    __tablename__ = "mouse_movements"

    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(String, index=True)
    x = Column(Float)
    y = Column(Float)
    timestamp = Column(DateTime, index=True)
