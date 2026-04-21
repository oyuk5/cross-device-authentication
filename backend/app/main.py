import os
from contextlib import asynccontextmanager

from fastapi import FastAPI
from sqlalchemy import create_engine

from app.routers import test, behavioral, auth, login_context
from db.base import Base
from db.connection import SessionLocal
from db.models.mouse_movement import MouseMovement


# TODO: this is just a placeholder file for docker compose, add new title and remove test endpoint with actual code
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://user:password@localhost/database")


@asynccontextmanager
async def lifespan(app: FastAPI):
    engine = create_engine(DATABASE_URL)
    SessionLocal.configure(bind=engine)
    Base.metadata.create_all(bind=engine)
    yield

app = FastAPI(title="Backend API", lifespan=lifespan)

app.include_router(test.router)
app.include_router(behavioral.router)
app.include_router(auth.router)
app.include_router(login_context.router)