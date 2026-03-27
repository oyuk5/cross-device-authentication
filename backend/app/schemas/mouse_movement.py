from pydantic import BaseModel, field_validator
from typing import List
from datetime import datetime


class MousePoint(BaseModel):
    """Data for one mouse movement"""
    x: int
    y: int
    t: int
    
    @field_validator('t')
    def convert_t(cls, value):
        return datetime.fromtimestamp(value / 1000)


class MouseMovementPayload(BaseModel):
    """Schema to store list of mouse movements"""
    session_id: str
    timestamp: int
    points: List[MousePoint]

    @field_validator('timestamp')
    def convert_timestamp(cls, value):
        return datetime.fromtimestamp(value / 1000)
