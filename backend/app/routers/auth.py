from fastapi import APIRouter, Response, HTTPException, Depends
from uuid import uuid4

from db.connection import SessionLocal
from db.models.user import User
from app.session import PostgresBackend, SessionData, cookie

router = APIRouter()

#TODO: implement password verification
#def verify_password(plain: str, hashed: str) -> bool 

#Login
@router.post("/login")
async def login(response: Response, username: str, password: str):
    db = SessionLocal()
    user = db.query(User).filter(User.username == username).first()
    if not user: #or not verify_password(...)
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