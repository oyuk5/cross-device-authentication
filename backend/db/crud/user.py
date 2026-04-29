# TODO: this is only placeholder for docker compose, update or remove later

from typing import Optional

from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.schemas.user import UserCreate, UserResponse
from app.security import get_password_hash
from db.models.user import User


class UserCRUD:
    def __init__(self, db: Session) -> None:
        """Initialize User CRUD

        Args:
            db (Session): current DB session
        """
        self.db = db

    def get_by_username(self, username: str) -> Optional[UserResponse]:
        """Get user by username

        Args:
            username (str): the username of the user to get

        Returns:
            UserResponse: the loaded user
        """
        user = self.db.query(User).filter(User.username == username).first()

        if user:
            return UserResponse.model_validate(user)

    def create(self, user: UserCreate) -> UserResponse:
        """Create new user

        Args:
            user (UserCreate): input to create the user

        Raises:
            HTTPException: if username already exists

        Returns:
            UserResponse: the created user
        """
        if self.get_by_username(user.username):
            raise HTTPException(
                status_code=400, detail="Username already exists")

        db_user = User(
            username=user.username, 
            password_hash=get_password_hash(user.password)
        )

        self.db.add(db_user)
        self.db.commit()
        self.db.refresh(db_user)

        return UserResponse.model_validate(db_user)
    
    def save_mfa_secret(self, username: str, encryted_secret: str) -> None:
        """Save encrypted MFA secret for the user after validation

        Args:
            username (str): username of the user to update
            encryted_secret (str): encrypted secret key generated for the user

        Raises:
            HTTPException: if username does not exist
        """
        user = self.db.query(User).filter(User.username == username).first()
        
        if user:
            user.mfa_secret = encryted_secret
            self.db.commit()
        else:
            raise HTTPException(status_code=400, detail="Username does not exist")
