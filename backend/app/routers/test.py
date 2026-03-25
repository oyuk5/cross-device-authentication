# TODO: this is only placeholder for docker compose, remove file

from datetime import datetime
from typing import Optional

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.schemas.test import TestRequest, TestResponse
from app.schemas.user import UserCreate, UserResponse
from db.connection import get_db
from db.crud.user import UserCRUD

from app.schemas.mouse_movement import MouseMovementPayload
from db.crud.mouse_movement import MovementCRUD


router = APIRouter(prefix="/test", tags=["Temporary test endpoints"])


@router.post("/test-endpoint", response_model=TestResponse, status_code=200)
async def test_endpoint(data: TestRequest):
    """Test endpoint with input and output"""
    return TestResponse(
        success=True,
        string_output=data.string_input,
        float_output=data.float_input or 0.0,
        timestamp=datetime.now()
    )


@router.get("/simple-get")
async def simple_get() -> dict:
    """Simple get endpoint"""
    return {"message": "this is a simple get endpoint"}


@router.post("/crate-user", response_model=UserResponse, status_code=200)
async def create_user(user: UserCreate, db: Session = Depends(get_db)):
    """Craete user with given username and password"""
    return UserCRUD(db).create(user)


@router.get("/get-user", response_model=Optional[UserResponse], status_code=200)
async def get_user(username: str, db: Session = Depends(get_db)):
    """Get user by username"""
    return UserCRUD(db).get_by_username(username)

@router.post("/movements", status_code=200)
async def receive_movements(payload: MouseMovementPayload, db: Session = Depends(get_db)):
    try:
        saved_count = MovementCRUD(db).create(payload)
        return {"success": True, "saved_points": saved_count}
    except Exception as e:
        return {"success": False, "error": str(e)}