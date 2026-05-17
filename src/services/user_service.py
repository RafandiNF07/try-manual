from sqlalchemy.orm import Session
from uuid import UUID

from src.models.db.user import User
from src.models.schemas.user import UserResponse
from src.repositories.user_repository import UserRepository


class UserService:
    """
    Service untuk menangani operasi user umum.
    
    Responsibilities:
    - Get user info
    - List users
    - Update user (non-auth)
    - Delete user
    """
    
    def __init__(self, db: Session, user_repo: UserRepository):
        """
        Initialize UserService
        
        Args:
            db: SQLAlchemy session untuk database
            user_repo: Repository untuk akses data User
        """
        self.db = db
        self.user_repo = user_repo
    
    def get_user(self, user_id: UUID) -> User | None:
        """
        Ambil user berdasarkan ID.
        
        Args:
            user_id: UUID dari user
            
        Returns:
            User | None: Objek user atau None jika tidak ditemukan
        """
        return self.db.query(User).filter(User.id == user_id).first()
    
    def list_users(self, skip: int = 0, limit: int = 10) -> list[User]:
        """
        Ambil list user dengan pagination.
        
        Args:
            skip: Jumlah record yang di-skip
            limit: Jumlah record yang diambil
            
        Returns:
            list[User]: List user
        """
        return self.db.query(User).offset(skip).limit(limit).all()
    
    def get_total_users(self) -> int:
        """
        Ambil total user di database.
        
        Returns:
            int: Total user
        """
        return self.db.query(User).count()
