from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from database import SessionLocal
from models import ContohTable

app = FastAPI()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def read_root():
    return {"message": "Server terhubung ke PostgreSQL"}


@app.get("/users/")
def get_users(db: Session = Depends(get_db)):
    users = db.query(ContohTable).all()
    return users
