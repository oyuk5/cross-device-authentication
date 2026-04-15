from sqlalchemy import Column, Integer, String, JSON, DateTime, ForeignKey
from db.base import Base
import datetime


class MouseFeatures(Base):
    __tablename__ = "mouse_features"

    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(String, index=True)
    velocities = Column(JSON)
    accelerations = Column(JSON)
    curvatures = Column(JSON)
