import hashlib
import secrets
from uuid import UUID
from datetime import datetime, timedelta, timezone
from typing import Optional
from pydantic import BaseModel
from jose import jwt, JWTError
from fastapi_sessions.backends.session_backend import SessionBackend
from fastapi_sessions.frontends.implementations import SessionCookie, CookieParameters
from fastapi_sessions.session_verifier import SessionVerifier
from db.models.auth_session import AuthSession

#Configs
SECRET_KEY = "SECRETKEY"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRES = 15

#Session will contain user_id instead of username
class SessionData(BaseModel):
    user_id: int

#Token hashing for security
def hash_token(token: str) -> str:
    return hashlib.sha256(token.encode()).hexdigest()

#Backend storing and retrieving sessions in db
class PostgresBackend(SessionBackend[UUID, SessionData]):
    def __init__(self, db):
        self.db = db

    async def create(self, session_id: UUID, data: SessionData):
        token_hash = hash_token(str(session_id))

        raw_token = secrets.token_urlsafe(32)
        token_hash = hash_token(raw_token)

        db_session = AuthSession(
            user_id=data.user_id,
            token_hash=token_hash,
            expires_at=datetime.now(timezone.utc) + timedelta(hours=1),
        )

        self.db.add(db_session)
        self.db.commit()

        return raw_token

    async def update(self, session_id: UUID, data: SessionData):
        pass

    async def read(self, session_id: UUID) -> Optional[SessionData]:
        token_hash = hash_token(str(session_id))

        session = (
            self.db.query(AuthSession)
            .filter(AuthSession.token_hash == token_hash)
            .first()
        )

        #Session does not exist
        if not session:
            return None

        #User logged out
        if session.revoked:
            return None

        #Session expired
        if session.expires_at.replace(tzinfo=timezone.utc) < datetime.now(timezone.utc):
            return None

        #Session valid
        return SessionData(user_id=session.user_id)

    #Logout
    async def delete(self, raw_token: str):
        token_hash = hash_token(raw_token)

        session = (
            self.db.query(AuthSession)
            .filter(AuthSession.token_hash == token_hash)
            .first()
        )

        if session:
            session.revoked = True
            self.db.commit()

def create_access_token(user_id: int, session_token: str):
    payload = {
        "sub": str(user_id), #Token is unique for each user
        "sid": session_token,
        "exp": datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRES),
    }

    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

def decode_access_token(token: str):
    try:
        return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    except JWTError:
        return None