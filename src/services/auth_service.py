import uuid
from datetime import datetime, timedelta, timezone
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError

from src.core import security
from src.core.config import settings
from src.models.db.user import User
from src.models.db.refresh_token import RefreshToken
from src.models.schemas.user import UserCreate, UserLogin
from src.repositories.user_repository import UserRepository
from src.repositories.refresh_token_repository import RefreshTokenRepository

class AuthService:
    """Service untuk menangani autentikasi user secara aman dan terstruktur"""
    
    # PERBAIKAN: Terima kedua repository di dalam constructor (__init__)
    def __init__(self, db: Session, user_repo: UserRepository, refresh_token_repo: RefreshTokenRepository):
        self.db = db
        self.user_repo = user_repo
        self.refresh_token_repo = refresh_token_repo
    
    def register(self, user_data: UserCreate) -> User:
        """Registrasi user baru"""
        existing_user = self.user_repo.get_by_username(user_data.username)
        if existing_user:
            raise ValueError(f"Username '{user_data.username}' sudah digunakan")
        
        password_hash = security.get_password_hash(user_data.password)
        new_user = User(username=user_data.username, password_hash=password_hash)
        
        try:
            saved_user = self.user_repo.save(new_user)
            self.db.commit()
            return saved_user
        except SQLAlchemyError as e:
            self.db.rollback()
            raise RuntimeError(f"Gagal menyimpan user: {str(e)}")

    def login(self, credentials: UserLogin) -> dict:
        """Login user, membuat JWT Access Token dan Opaque Refresh Token"""
        user = self.user_repo.get_by_username(credentials.username)
        
        if not user or not security.verify_password(credentials.password, user.password_hash):
            raise ValueError("Username atau password salah")
            
        access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
        access_token = security.create_access_token(
            data={"sub": str(user.id)}, expires_delta=access_token_expires
        )

        # Membuat Opaque Token aman
        opaque_token = security.generate_refresh_token()
        refresh_expires_at = datetime.now(timezone.utc) + timedelta(days=7)

        db_refresh_token = RefreshToken(
            user_id=user.id,
            token=opaque_token,
            expires_at=refresh_expires_at
        )
        try:
            self.refresh_token_repo.save(db_refresh_token)
            self.db.commit() 
            return {
                "access_token": access_token,
                "refresh_token": opaque_token
            }
        except SQLAlchemyError as e:
            self.db.rollback()
            raise RuntimeError(f"Gagal memproses login di database: {str(e)}")

    def get_user_by_id(self, user_id: str) -> User | None:
        """Ambil data user berdasarkan ID string/UUID"""
        try:
            valid_uuid = uuid.UUID(user_id)
        except ValueError:
            return None
        return self.user_repo.get_by_id(valid_uuid)
    
    def renew_access_token(self, token_string: str) -> dict[str, str]:
        """Menukarkan Opaque Refresh Token dari cookie dengan JWT Access Token baru"""
        refresh_token_record = self.refresh_token_repo.get_by_token(token_string)
        
        if not refresh_token_record or refresh_token_record.revoked:
            raise ValueError("Refresh token tidak valid atau sudah dicabut")
        
        expires_at = refresh_token_record.expires_at
        if expires_at.tzinfo is None:
            expires_at = expires_at.replace(tzinfo=timezone.utc)
        else:
            expires_at = expires_at.astimezone(timezone.utc)

        if expires_at < datetime.now(timezone.utc):
            raise ValueError("Refresh token sudah kedaluwarsa, silakan login ulang")

        access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
        new_access_token = security.create_access_token(
            data={"sub": str(refresh_token_record.user_id)}, 
            expires_delta=access_token_expires
        )

        new_refresh_token = security.generate_refresh_token()
        new_refresh_token_record = RefreshToken(
            user_id=refresh_token_record.user_id,
            token=new_refresh_token,
            expires_at=datetime.now(timezone.utc) + timedelta(days=7),
        )

        try:
            self.refresh_token_repo.save(new_refresh_token_record)
            self.refresh_token_repo.revoke_token(token_string)
            self.db.commit()
            return {
                "access_token": new_access_token,
                "refresh_token": new_refresh_token,
            }
        except SQLAlchemyError as e:
            self.db.rollback()
            raise RuntimeError(f"Gagal me-refresh token di database: {str(e)}")
    
    def logout(self, token_string: str) -> None:
        """Logika bisnis untuk logout: mematikan refresh token di database"""
        try:
            self.refresh_token_repo.revoke_token(token_string)
            self.db.commit()
        except SQLAlchemyError as e:
            self.db.rollback()
            raise RuntimeError(f"Gagal memproses logout di database: {str(e)}")