from pydantic import BaseModel
from typing import List

class MousePoint(BaseModel):
    x: int
    y: int
    t: int

class MouseMovementPayload(BaseModel):
    session_id: str
    timestamp: int
    points: List[MousePoint]