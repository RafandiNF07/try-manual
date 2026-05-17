from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from src.core import security
from src.database.base import get_db
from src.models.db.user import User
from src.repositories.user_repository import UserRepository
from src.repositories.refresh_token_repository import RefreshTokenRepository
from src.services.auth_service import AuthService

security_scheme = HTTPBearer()

def get_auth_service(db: Session = Depends(get_db)) -> AuthService:
    """Factory function untuk menginstansiasi AuthService secara sah"""
    user_repo = UserRepository(db)
    refresh_token_repo = RefreshTokenRepository(db)
    # Dependency Injection yang benar: inject kedua repo ke service
    return AuthService(db, user_repo=user_repo, refresh_token_repo=refresh_token_repo)


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security_scheme),
    auth_service: AuthService = Depends(get_auth_service) 
) -> User:
    """Dependency untuk mengunci endpoint (Patuh penuh pada SoC)"""
    token = credentials.credentials
    
    try:
        # PERBAIKAN: Gunakan fungsi wrapper dari security.py, jangan jwt.decode langsung
        payload = security.decode_access_token(token)
        user_id = payload.get("sub")
        if not user_id:
            raise ValueError("Token tidak memiliki sub payload")
            
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(e),
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Ambil data user via Service Layer
    user = auth_service.get_user_by_id(str(user_id))
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="User pemilik token tidak ditemukan"
        )
        
    return user