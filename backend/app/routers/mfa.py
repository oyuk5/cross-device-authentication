from fastapi import Depends, APIRouter
from sqlalchemy.orm import Session

from db.connection import get_db
from authentication.mfa import MFA
from fastapi import HTTPException
from authentication.dependencies import get_current_user, get_pending_user, create_access_token
from db.models.user import User
from db.crud.user import UserCRUD


router = APIRouter(prefix="/mfa", tags=["Multi-Factor Authentication"])


@router.get("/setup")
async def mfa_setup(username: str = Depends(get_current_user)):
    """Setup MFA for the current user"""
    mfa = MFA()
    secret, encrypted_secret = mfa.generate_key()

    url = mfa.get_url(secret, username)

    return {"qr_url": url, "secret": encrypted_secret}


@router.post("/enable")
async def mfa_enable(secret: str, code: str, username: str = Depends(get_current_user), db: Session = Depends(get_db)):
    """Enable MFA by sending OTP code for the first time"""
    mfa = MFA()
    
    if not mfa.verify(secret, code):
        raise HTTPException(status_code=400, detail="Invalid OTP code")
    
    UserCRUD(db).save_mfa_secret(username, secret)
    
    return {"message": "MFA enabled for user"}


@router.post("/verify")
async def mfa_verify(code: str, user: User = Depends(get_pending_user), db: Session = Depends(get_db)):
    """Verify OTP code for pending user"""
    mfa = MFA()

    if not mfa.verify(user.mfa_secret, code):
        raise HTTPException(status_code=401, detail="Invalid OTP code")
    
    token = create_access_token(data={"username": user.username, "mfa_required": False})
    return {"access_token": token, "token_type": "bearer"}
