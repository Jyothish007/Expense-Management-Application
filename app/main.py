from fastapi import FastAPI
from app.routes.expenses import router
from app.database import SessionLocal

app = FastAPI()

app.include_router(router)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()