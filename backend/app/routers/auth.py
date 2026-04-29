from fastapi import APIRouter, Response, HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from uuid import uuid4

from db.connection import SessionLocal
from db.models.user import User
from db.models.mfa_factor import MfaFactor
from db.models.auth_session import AuthSession
from app.session import PostgresBackend, SessionData, create_access_token, decode_access_token, hash_token
from app.schemas.user import UserCreate
from app.security import get_password_hash, verify_password
from app import mfa
from pydantic import BaseModel

router = APIRouter()
security = HTTPBearer()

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
        password_hash=get_password_hash(payload.password),
    )
    db.add(new_user)
    db.commit()

    secret = mfa.generate_secret()
    factor = MfaFactor(user_id=new_user.id, secret=secret, verified=False)
    db.add(factor)
    db.commit()

    qr_data_url = mfa.generate_qr_data_url(secret, payload.username)

    return {
        "message": "Registered",
        "user_id": new_user.id,
        "qr_data_url": qr_data_url,
        "secret": secret,
    }


class MfaVerifySetupBody(BaseModel):
    user_id: int
    code: str


@router.post("/mfa/verify-setup")
async def mfa_verify_setup(payload: MfaVerifySetupBody):
    db = SessionLocal()
    factor = (
        db.query(MfaFactor)
        .filter(MfaFactor.user_id == payload.user_id, MfaFactor.verified == False)
        .order_by(MfaFactor.id.desc())
        .first()
    )
    if not factor:
        raise HTTPException(status_code=404, detail="No pending MFA enrollment found")

    if not mfa.verify_code(factor.secret, payload.code):
        raise HTTPException(status_code=400, detail="Invalid code")

    factor.verified = True
    user = db.query(User).filter(User.id == payload.user_id).first()
    if user:
        user.mfa_enabled = True
    db.commit()

    return {"message": "MFA enrolled"}


#Login
@router.post("/login")
async def login(response: Response, payload: UserCreate):
    db = SessionLocal()
    user = db.query(User).filter(User.username == payload.username).first()
    if not user or not verify_password(payload.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    backend = PostgresBackend(db)

    session_token = await backend.create(uuid4(), SessionData(user_id=user.id))

    access_token = create_access_token(user.id, session_token)

    # TODO: replace with risk engine call when behavioral model is ready
    return {"access_token": access_token,
            "token_type": "bearer",
            "mfa_required": True,}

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

    return user_id, session_token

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

    if not payload:
        raise HTTPException(status_code=401, detail="Invalid token")
    
    session_token = payload["sid"]
    await backend.delete(session_token)

    return {"message": "Logged out"}


class MfaVerifyLoginBody(BaseModel):
    code: str


@router.post("/mfa/verify-login")
async def mfa_verify_login(
    payload: MfaVerifyLoginBody,
    current=Depends(get_current_user),
):
    user_id, session_token = current
    db = SessionLocal()

    factor = (
        db.query(MfaFactor)
        .filter(MfaFactor.user_id == user_id, MfaFactor.verified == True)
        .first()
    )
    if not factor:
        raise HTTPException(status_code=400, detail="MFA not enrolled")

    if not mfa.verify_code(factor.secret, payload.code):
        raise HTTPException(status_code=400, detail="Invalid code")

    session_row = (
        db.query(AuthSession)
        .filter(AuthSession.token_hash == hash_token(session_token))
        .first()
    )
    if session_row:
        session_row.is_mfa_verified = True
        db.commit()

    return {"message": "MFA verified"}
