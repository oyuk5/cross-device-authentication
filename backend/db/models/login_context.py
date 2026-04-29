from sqlalchemy import Column, Integer, String, DateTime
from db.base import Base   


class LoginContext(Base):
    __tablename__ = "login_context"

    id                  = Column(Integer, primary_key=True, index=True)
    user_agent          = Column(String(512), nullable=False)
    device_type         = Column(String(16), nullable=False)
    os_name             = Column(String(64), nullable=False)
    browser_name        = Column(String(64), nullable=False)
    login_timestamp_utc = Column(DateTime(timezone=True), nullable=False)
    timezone            = Column(String(64), nullable=False)
    # and IPv4-mapped IPv6 (max 45, e.g. "::ffff:192.168.1.1")
    ip_address          = Column(String(45),  nullable=True)