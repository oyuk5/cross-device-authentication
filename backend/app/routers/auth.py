from fastapi import APIRouter, Response, HTTPException, Depends
from uuid import uuid4
from app.schemas.user import UserCreate

from db.connection import SessionLocal
from db.models.user import User
from app.session import PostgresBackend, SessionData, cookie

router = APIRouter()

#TODO: implement password verification
#def verify_password(plain: str, hashed: str) -> bool


@router.post("/register", status_code=201)
async def register(payload: UserCreate):
    db = SessionLocal()
    existing = db.query(User).filter(User.username == payload.username).first()
    if existing:
        raise HTTPException(status_code=409, detail="Username already exists")

    new_user = User(
        username=payload.username,
        password_hash=payload.password
    )
    db.add(new_user)
    db.commit()
    return {"message": "Registered"}

#Login
@router.post("/login")
async def login(response: Response, payload: UserCreate):
    db = SessionLocal()
    user = db.query(User).filter(User.username == payload.username).first()
    if not user or user.password_hash != payload.password:
        raise HTTPException(status_code=401)

    session_id = uuid4()
    backend = PostgresBackend(db)
    await backend.create(session_id, SessionData(user_id=user.id))
    cookie.attach_to_response(response, session_id)

    return {"message": "Logged in"}

#Logout
@router.post("/logout")
async def logout(response: Response, session_id=Depends(cookie)):
    db = SessionLocal()
    backend = PostgresBackend(db)
    await backend.delete(session_id)
    cookie.delete_from_response(response)

    return {"message": "Logged out"}