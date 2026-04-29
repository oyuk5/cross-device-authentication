from sqlalchemy import Column, Integer, String, Boolean, TIMESTAMP, ForeignKey, func
from db.base import Base


class AuthSession(Base):
    __tablename__ = "auth_sessions"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    token_hash = Column(String, unique=True, nullable=False)
    is_mfa_verified = Column(Boolean, default=False)
    expires_at = Column(TIMESTAMP, nullable=False)
    revoked = Column(Boolean, default=False)
    created_at = Column(TIMESTAMP, server_default=func.now())
