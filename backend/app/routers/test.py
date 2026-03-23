# TODO: this is only placeholder for docker compose, remove file

from typing import Optional

from fastapi import APIRouter, Depends
from datetime import datetime
from sqlalchemy.orm import Session

from app.schemas.test import TestRequest, TestResponse
from app.schemas.user import UserCreate, UserResponse
from db.connection import get_db
from db.crud.user import UserCRUD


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
