from pydantic import BaseModel

class KeystrokeCreate(BaseModel):
    user_id: int
    key: str
    timestamp: str

class CursorCreate(BaseModel):
    user_id: int
    x: float
    y: float
    timestamp: str
    