from sqlalchemy.orm import Session
from api.models import User, Post

def get_users(db: Session):
    return db.query(User).all()

def get_posts(db: Session):
    return db.query(Post).all()
