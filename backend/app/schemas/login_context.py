import re
from pydantic import BaseModel, Field, field_validator
from datetime import datetime

# Covers IPv4 and IPv6 
# IPv4-mapped IPv6 = 45 chars.
IPV4_RE = re.compile(
    r"^(\d{1,3}\.){3}\d{1,3}$"
)
IPV6_RE = re.compile(
    r"^[0-9a-fA-F:]{2,39}$"
)


class LoginContextCreate(BaseModel):
    user_agent:          str      = Field(..., max_length=512)
    device_type:         str      = Field(..., pattern=r"^(mobile|tablet|desktop)$")
    os_name:             str      = Field(..., max_length=64)
    browser_name:        str      = Field(..., max_length=64)
    login_timestamp_utc: datetime
    timezone:            str      = Field(..., max_length=64)

    # Optional here so the schema can still be used for body parsing before
    # the route enriches it.
    ip_address: str = Field(default="unknown", max_length=45)

    @field_validator("ip_address")
    @classmethod
    def validate_ip(cls, v: str) -> str:
        if v == "unknown":
            return v
        if IPV4_RE.match(v) or IPV6_RE.match(v):
            return v
        raise ValueError(f"Invalid IP address format: {v}")

    model_config = {"str_strip_whitespace": True}