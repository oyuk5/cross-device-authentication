from fastapi import Depends, APIRouter
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from db.connection import get_db
from authentication.dependencies import create_access_token
from db.crud.user import UserCRUD


router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/login")
async def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    """Login user"""
    user = UserCRUD(db).get_by_username(form_data.username)
    
    if user:
        token = create_access_token(data={"username": user.username, "mfa_required": True})
        return {"access_token": token, "token_type": "bearer"}
