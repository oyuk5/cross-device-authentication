from fastapi import Depends, APIRouter
from sqlalchemy.orm import Session

from app.schemas.mouse_movement import MouseMovementPayload
from db.crud.mouse_movement import MovementCRUD
from db.crud.keystroke import KeystrokeCRUD
from app.schemas.keystroke import KeystrokePayload
from db.connection import get_db


router = APIRouter(prefix="/behavioral", tags=["Behavioral data collection"])


@router.post("/keystrokes", status_code=200)
async def receive_keystrokes(payload: KeystrokePayload, db: Session = Depends(get_db)):
    """Receive and store keystrokes"""
    try:
        saved_count = KeystrokeCRUD(db).create(payload)
        return {"success": True, "saved_points": saved_count}
    except Exception as e:
        return {"success": False, "error": str(e)}


@router.post("/movements", status_code=200)
async def receive_movements(payload: MouseMovementPayload, db: Session = Depends(get_db)):
    """Receive and store mouse movements"""
    try:
        saved_count = MovementCRUD(db).create(payload)
        return {"success": True, "saved_points": saved_count}
    except Exception as e:
        return {"success": False, "error": str(e)}
