from sqlalchemy.orm import Session
from db.models.keystroke import Keystroke
from app.schemas.keystroke import KeystrokePayload


class KeystrokeCRUD:
    def __init__(self, db: Session):
        self.db = db

    def create(self, payload: KeystrokePayload) -> int:
        """Create new keystroke

        Args:
            payload (KeystrokePayload): keystroke data containing key, press time, release time

        Returns:
            int: number of rows stored in table
        """
        db_points = [
            Keystroke(
                session_id=payload.session_id,
                key=point.key,
                press_time=point.press_time,
                release_time=point.release_time
            )
            for point in payload.points
        ]

        self.db.add_all(db_points)
        self.db.commit()

        return len(db_points)
