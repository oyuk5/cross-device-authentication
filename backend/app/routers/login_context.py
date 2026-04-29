from fastapi import APIRouter, Depends, Request, status
from sqlalchemy.orm import Session

from schemas.login_context import LoginContextCreate
from crud.login_context import create_login_context
from utils.ip import extract_ip
from db.session import get_db        

router = APIRouter(prefix="/api/v1", tags=["Login Context"])


@router.post(
    "/login-context",
    status_code=status.HTTP_201_CREATED,
)
async def receive_login_context(
    payload: LoginContextCreate,
    db: Session = Depends(get_db),
):
    # The frontend payload does not include ip_address at all.
    ip = extract_ip(request)

    # Attach to payload before passing to CRUD
    payload.ip_address = ip

    """
    Receives non-behavioral login context from the frontend.
    Validates via Pydantic, then persists via the CRUD layer.
    """
    record = create_login_context(db=db, data=payload)
    return {"status": "ok", "id": record.id}
