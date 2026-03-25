# TODO: this is only placeholder for docker compose, update or remove later

from db.base import Base
from sqlalchemy import Column, Integer, String, BigInteger


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    timestamp = Column(BigInteger, index=True)
