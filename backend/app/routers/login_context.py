from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.schemas.login_context import LoginContextCreate
from db.crud.login_context import create_login_context
from db.connection import get_db           

router = APIRouter(prefix="/api/v1", tags=["Login Context"])


@router.post(
    "/login-context",
    status_code=status.HTTP_201_CREATED,
)
async def receive_login_context(
    payload: LoginContextCreate,
    db: Session = Depends(get_db),
):
    """
    Receives non-behavioral login context from the frontend.
    Validates via Pydantic, then persists via the CRUD layer.
    """
    record = create_login_context(db=db, data=payload)
    return {"status": "ok", "id": record.id}