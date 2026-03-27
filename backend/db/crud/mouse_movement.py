from sqlalchemy.orm import Session
from db.models.mouse_movement import MouseMovement
from app.schemas.mouse_movement import MouseMovementPayload


class MovementCRUD:
    def __init__(self, db: Session):
        self.db = db

    def create(self, payload: MouseMovementPayload) -> int:
        """Create new mouse movement

        Args:
            payload (MouseMovementPayload): mouse movement data containing x, y coordinates and timestamp

        Returns:
            int: number of rows stored in table
        """
        db_points = [
            MouseMovement(
                session_id=payload.session_id,
                x=point.x,
                y=point.y,
                timestamp=point.t
            )
            for point in payload.points
        ]

        self.db.add_all(db_points)
        self.db.commit()

        return len(db_points)
