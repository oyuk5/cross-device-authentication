# TODO: this is only temporary, update or remove later

from db.base import Base
from sqlalchemy import Column, Integer, String, BigInteger, Boolean
from sqlalchemy.orm import mapped_column


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    mfa_enabled = Column(Boolean, nullable=False, default=False)
    mfa_secret = mapped_column(String(255), nullable=True)
