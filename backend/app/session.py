import hashlib
from uuid import UUID
from datetime import datetime, timedelta, timezone
from typing import Optional
from pydantic import BaseModel
from fastapi_sessions.backends.session_backend import SessionBackend
from fastapi_sessions.frontends.implementations import SessionCookie, CookieParameters
from fastapi_sessions.session_verifier import SessionVerifier

from db.models.auth_session import AuthSession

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

        db_session = AuthSession(
            user_id=data.user_id,
            token_hash=token_hash,
            expires_at=datetime.now(timezone.utc) + timedelta(hours=1),
        )

        self.db.add(db_session)
        self.db.commit()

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
        if session.expires_at < datetime.now(timezone.utc):
            return None

        #Session valid
        return SessionData(user_id=session.user_id)

    #Logout
    async def delete(self, session_id: UUID):
        token_hash = hash_token(str(session_id))

        session = (
            self.db.query(AuthSession)
            .filter(AuthSession.token_hash == token_hash)
            .first()
        )

        if session:
            session.revoked = True
            self.db.commit()

#FastAPI requests connection

cookie = SessionCookie(
    cookie_name = "cookie",
    identifier = "general_verifier",
    auto_error = True,
    secret_key = "HIDDENSECRETKEYTRUSTME",
    cookie_params = CookieParameters(), #no security
)

#Session verifier
class BasicVerifier(SessionVerifier):
    def __init__(self, backend):
        self.backend = backend

    @property
    def identifier(self):
        return "general_verifier"

    @property
    def auto_error(self):
        return True

    async def verify_session(self, model: SessionData):
        #TODO: check wether user still exists, check MFA, check account status
        return True