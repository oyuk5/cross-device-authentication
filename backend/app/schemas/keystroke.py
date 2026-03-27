from pydantic import BaseModel, field_validator
from typing import List
from datetime import datetime


class KeystrokePoint(BaseModel):
    """Data for one keystroke"""
    key: str
    press_time: int
    release_time: int
    
    @field_validator('press_time')
    def convert_press_time(cls, value):
        return datetime.fromtimestamp(value / 1000)
    
    @field_validator('release_time')
    def convert_release_time(cls, value):
        return datetime.fromtimestamp(value / 1000)


class KeystrokePayload(BaseModel):
    """Schame to store list of keystrokes"""
    session_id: str
    timestamp: int
    points: List[KeystrokePoint]
    
    @field_validator('timestamp')
    def convert_timestamp(cls, value):
        return datetime.fromtimestamp(value / 1000)
