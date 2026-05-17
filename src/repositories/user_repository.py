# src/repositories/user_repo.py
import uuid
from sqlalchemy.orm import Session
from src.models.db.user import User

class UserRepository:
    def __init__(self, db: Session):
        self.db = db

    def save(self, user: User) -> User:
        self.db.add(user)
        self.db.flush() # Flush agar data tercatat di session DB, siap di-commit
        return user

    def get_by_username(self, username: str) -> User | None:
        user = self.db.query(User).filter(User.username == username).first()
        return user

    def get_by_id(self, user_id: uuid.UUID) -> User | None:
        user = self.db.query(User).filter(User.id == user_id).first()
        return user