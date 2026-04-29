from sqlalchemy import Column, Integer, String, Boolean, TIMESTAMP, ForeignKey, Text, func
from db.base import Base


class MfaFactor(Base):
    __tablename__ = "mfa_factors"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    secret = Column(Text, nullable=False)
    verified = Column(Boolean, default=False)
    created_at = Column(TIMESTAMP, server_default=func.now())
