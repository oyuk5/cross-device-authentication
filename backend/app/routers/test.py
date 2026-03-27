# TODO: remove when user authentication is implemented
from typing import Optional

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.schemas.user import UserCreate, UserResponse
from db.connection import get_db
from db.crud.user import UserCRUD


router = APIRouter(prefix="/test", tags=["Temporary test endpoints"])


@router.post("/crate-user", response_model=UserResponse, status_code=200)
async def create_user(user: UserCreate, db: Session = Depends(get_db)):
    """Craete user with given username and password"""
    return UserCRUD(db).create(user)


@router.get("/get-user", response_model=Optional[UserResponse], status_code=200)
async def get_user(username: str, db: Session = Depends(get_db)):
    """Get user by username"""
    return UserCRUD(db).get_by_username(username)
