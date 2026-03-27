from fastapi import FastAPI, Depends, APIRouter
from sqlalchemy.orm import session
from app.schemas.behavioral import KeystrokeCreate, CursorCreate
from db.connection import get_db
from starlette import status

router = APIRouter(
    prefix="/behavioral",
    tags=["behavioral"], )

@router.post("/keystroke", status_code=201)
async def store_keystroke(keystroke: KeystrokeCreate, db: session = Depends(get_db)):
    pass

@router.post("/cursor", status_code=201)
async def store_cursor(cursor: CursorCreate, db: Session = Depends(get_db)):
    pass