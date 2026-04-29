from typing import Optional

from fastapi import Depends, HTTPException
from app.schemas.user import UserResponse
from db.crud.user import UserCRUD
import jwt
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordBearer
from db.connection import get_db
import os
from datetime import datetime, timezone, timedelta


JWT_KEY = os.getenv("JWT_KEY", "key")
JWT_ALGORITHM = os.getenv("JWT_ALGORITHM", "algorithm")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")


def create_access_token(data: dict) -> str:
    """Create access token from the given data

    Args:
        data (dict): data to encode in the token

    Returns:
        str: token created from the encoded data (valid for 30 minutes)
    """
    to_encode = data.copy()
    
    expire = datetime.now(timezone.utc) + timedelta(minutes=30)
    to_encode.update({"expire": expire})
    
    return jwt.encode(data, JWT_KEY, algorithm=JWT_ALGORITHM)


async def get_current_user(token: str = Depends(oauth2_scheme)) -> str:
    """Get current user from token

    Args:
        token (str): access token

    Raises:
        HTTPException: 403, when MFA verification required for the user
        HTTPException: 401, when no username in the access token

    Returns:
        str: The username of the current user
    """
    payload = jwt.decode(token, JWT_KEY, algorithms=JWT_ALGORITHM)

    if payload.get("mfa_required"):
        raise HTTPException(
            status_code=403, detail="MFA required to login")

    username = payload.get("username")

    if username:
        return username
    else:
        raise HTTPException(
            status_code=401, detail="Not username in token")


async def get_pending_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)) -> Optional[UserResponse]:
    """Get pending user from token

    Args:
        token (str): access token
        db (Session): DB connection session

    Raises:
        HTTPException: 403, when MFA is not required for the token
        HTTPException: 401, when no username in the access token

    Returns:
        Optional[UserResponse]: user ID and MFA secret when username exists, otherwise None
    """
    payload = jwt.decode(token, JWT_KEY, algorithms=JWT_ALGORITHM)

    if not payload.get("mfa_required"):
        raise HTTPException(
            status_code=403, detail="MFA not required for token")

    username = payload.get("username")

    if username:
        return UserCRUD(db).get_by_username(username)
    else:
        raise HTTPException(
            status_code=401, detail="Not username in token")
