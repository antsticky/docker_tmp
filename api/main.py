from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from api.database import SessionLocal
from api.crud import get_users, get_posts
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # or ["*"] for development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/users")
def read_users(db: Session = Depends(get_db)):
    return get_users(db)

@app.get("/posts")
def read_posts(db: Session = Depends(get_db)):
    return get_posts(db)
