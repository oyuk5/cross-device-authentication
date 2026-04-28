from fastapi import APIRouter, Response, HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from uuid import uuid4

from db.connection import SessionLocal
from db.models.user import User
from app.session import PostgresBackend, SessionData, create_access_token, decode_access_token

router = APIRouter()
security = HTTPBearer()

#TODO: implement password verification
#def verify_password(plain: str, hashed: str) -> bool 

#Login
@router.post("/login")
async def login(response: Response, username: str, password: str):
    db = SessionLocal()
    user = db.query(User).filter(User.username == username).first()
    if not user: #or not verify_password(...)
        raise HTTPException(status_code=401, detail="Invalid credentials")

    backend = PostgresBackend(db)
    
    session_token = await backend.create(user.id)

    access_token = create_access_token(user.id, session_token)

    return {"access_token": access_token,
            "token_type": "bearer",}

async def get_current_user(
        credentials: HTTPAuthorizationCredentials = Depends(security),
):
    db = SessionLocal()
    backend = PostgresBackend(db)

    token = credentials.credentials
    payload = decode_access_token(token)

    if not payload:
        raise HTTPException(status_code=401, detail="Invalid token")
    
    user_id = int(payload["sub"])
    session_token = payload["sid"]

    session = await backend.read(session_token)

    if not session:
        raise HTTPException(status_code=401, detail="Invalid session")
    
    return user_id

#Logout
@router.post("/logout")
async def logout(credentials: HTTPAuthorizationCredentials = Depends(security),):
    db = SessionLocal()
    backend = PostgresBackend(db)
    token = credentials.credentials #extracts JWT token string from request
    payload = decode_access_token(token)

    if not payload:
        raise HTTPException(status_code=401, detail="Invalid token")
    
    session_token = payload["sid"]
    await backend.delete(session_token)

    return {"message": "Logged out"}