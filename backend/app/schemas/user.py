# TODO: this is only placeholder, update or remove later
from pydantic import BaseModel, ConfigDict


class UserBase(BaseModel):
    """User base"""
    username: str


class UserCreate(UserBase):
    """Schema to create a user"""
    password: str


class UserResponse(UserBase):
    """Schema to return a user as a response"""
    model_config = ConfigDict(from_attributes=True)
    id: int
    mfa_secret: str | None
