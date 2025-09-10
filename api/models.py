from sqlalchemy import Column, Integer, String, Text, ForeignKey, TIMESTAMP
from api.database import Base

class User(Base):
    __tablename__ = "users"
    __table_args__ = {"schema": "my_schema"}
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), nullable=False)
    email = Column(String(100), unique=True, nullable=False)

class Post(Base):
    __tablename__ = "posts"
    __table_args__ = {"schema": "my_schema"}
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("my_schema.users.id"))
    title = Column(String(100))
    content = Column(Text)
    created_at = Column(TIMESTAMP)
