from pydantic import BaseModel, Field
from datetime import datetime


class LoginContextCreate(BaseModel):
    user_agent: str = Field(..., max_length=512)
    device_type: str = Field(..., pattern=r"^(mobile|tablet|desktop)$")
    os_name: str = Field(..., max_length=64)
    browser_name: str = Field(..., max_length=64)
    login_timestamp_utc: datetime          # FastAPI auto-parses ISO 8601 strings
    timezone: str = Field(..., max_length=64)  # e.g. "Europe/Amsterdam"

    model_config = {"str_strip_whitespace": True}