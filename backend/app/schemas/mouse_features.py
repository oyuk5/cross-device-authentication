from pydantic import BaseModel, Field
from typing import List
from datetime import datetime

class MouseFeaturesPayload(BaseModel):
    session_id: str
    velocities: List[float]
    accelerations: List[float]
    curvatures: List[float]
