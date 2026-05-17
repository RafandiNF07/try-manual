"""Database session management"""

from sqlalchemy.orm import Session

from src.database.base import SessionLocal


def get_session() -> Session:
    """Get database session"""
    return SessionLocal()
