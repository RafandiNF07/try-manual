from uuid import UUID as UUIDType
from datetime import datetime
from pydantic import BaseModel, Field, ConfigDict

class UserBase(BaseModel):
    '''Base schema untuk User dengan field umum'''
    username: str = Field(..., min_length=3, max_length=50, description="Username unik untuk pengguna")

class UserCreate(UserBase):
    '''Schema untuk membuat User baru'''
    password: str = Field(..., min_length=6, description="Password untuk pengguna")

class UserLogin(UserBase):
    '''Schema untuk login User'''
    password: str = Field(..., description="Password pengguna")

class UserResponse(UserBase):
    '''Schema untuk response User'''
    id: UUIDType = Field(..., description="ID unik pengguna")
    created_at: datetime = Field(..., description="Waktu pembuatan pengguna")
    updated_at: datetime = Field(..., description="Waktu pembaruan terakhir pengguna")

    # Konfigurasi Pydantic V2 untuk membaca dari objek SQLAlchemy
    model_config = ConfigDict(from_attributes=True)