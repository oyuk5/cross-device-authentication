from sqlalchemy.orm import Session
from app.schemas.mouse_features import MouseFeaturesPayload
from typing import Dict, List


class MouseFeaturesCRUD:
    def __init__(self, db: Session):
        self.db = db

    def create_features(self, payload: MouseFeaturesPayload):
        db_features = BehavioralFeatures(
            session_id=payload.session_id,
            velocities=payload.velocities,
            accelerations=payload.accelerations,
            curvatures=payload.curvatures
        )
        self.db.add(db_features)
        self.db.commit()
        return db_features