# TODO: this is only placeholder for docker compose, remove file

from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class TestRequest(BaseModel):
    """Test input schema"""
    string_input: str = Field("string", min_length=3, max_length=50)
    float_input: Optional[float] = Field(None, ge=0)


class TestResponse(BaseModel):
    """Test output schema"""
    success: bool
    string_output: str
    float_output: float
    timestamp: datetime
