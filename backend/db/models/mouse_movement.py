from sqlalchemy import Column, Integer, String, BigInteger
from db.base import Base

class MouseMovement(Base):
    __tablename__ = "mouse_movements"

    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(String, index=True)
    x = Column(Integer)
    y = Column(Integer)
    timestamp = Column(BigInteger, index=True)