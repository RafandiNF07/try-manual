from fastapi import APIRouter, Depends, HTTPException, status, Response, Cookie
from sqlalchemy.orm import Session

from src.database.base import get_db
from src.models.schemas.user import UserCreate, UserLogin
from src.services.auth_service import AuthService
from src.api.v1.endpoints.deps import get_auth_service, get_current_user as get_current_user_dep

router = APIRouter(prefix="/users", tags=["users"])

@router.post("/register", status_code=status.HTTP_201_CREATED)
def register(user_data: UserCreate, auth_service: AuthService = Depends(get_auth_service)):
    """Endpoint untuk registrasi user baru"""
    try:
        new_user = auth_service.register(user_data)
        return {"id": new_user.id, "username": new_user.username}
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except RuntimeError as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))
    
@router.post("/login", status_code=status.HTTP_200_OK)
def login(response: Response,
          credentials: UserLogin, 
          auth_service: AuthService = Depends(get_auth_service)):
    """Endpoint untuk login user dan mendapatkan access token"""
    try:
        result = auth_service.login(credentials)
        response.set_cookie(
            key="refresh_token",
            value=result["refresh_token"],
            httponly=True,
            secure=True,  # Pastikan ini hanya dikirim melalui HTTPS
            samesite="strict",
            max_age=7 * 24 * 3600  # Sesuaikan dengan masa berlaku token
        )
        return {
            "access_token": result["access_token"],
            "token_type": "bearer",
            "message": "Login berhasil"
        }
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=str(e))
    except RuntimeError as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))   
    
@router.get("/me", status_code=status.HTTP_200_OK)
def get_me(user = Depends(get_current_user_dep)):
    """Endpoint untuk mendapatkan data user saat ini berdasarkan token"""
    return {"id": user.id, "username": user.username, "created_at": user.created_at}

@router.post("/refresh", status_code=status.HTTP_200_OK)
def refresh_token(
    response: Response,
    refresh_token: str | None = Cookie(None, alias="refresh_token"),
    auth_service: AuthService = Depends(get_auth_service)
    ):
    """Endpoint untuk me-refresh access token menggunakan refresh token yang disimpan di cookie"""
    if not refresh_token:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Refresh token tidak ditemukan")
    
    try:
        result = auth_service.renew_access_token(refresh_token)
        response.set_cookie(
            key="refresh_token",
            value=result["refresh_token"],
            httponly=True,
            secure=True,
            samesite="strict",
            max_age=7 * 24 * 3600,
        )
        return {"access_token": result["access_token"], "token_type": "bearer"}
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=str(e))
    except RuntimeError as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))
    

@router.post("/logout", status_code=status.HTTP_200_OK)
def logout_user(
        response: Response,
        # Ambil cookie refresh_token yang aktif saat ini
        refresh_token: str | None = Cookie(None),
        auth_service: AuthService = Depends(get_auth_service)
    ):
    """
    Endpoint Logout (RPC Style):
    Mencabut hak akses token di database dan menghapus cookie dari browser.
    """
    # 1. Jika cookie ada, matikan tokennya di database lokal
    if refresh_token:
        try:
            auth_service.logout(refresh_token)
        except RuntimeError as e:
            raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))
            
    # 2. Paksa browser untuk menghapus cookie bernama 'refresh_token'
    response.delete_cookie(
        key="refresh_token",
        httponly=True,
        samesite="strict", # Samakan dengan konfigurasi saat login
        secure=True
    )
    
    return {"message": "Logout berhasil, sesi Anda telah dihapus dengan aman."}