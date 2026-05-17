from typing import Optional
from pydantic_settings import BaseSettings, SettingsConfigDict  # Tambahkan SettingsConfigDict


class Settings(BaseSettings):
    """Application settings"""

    # API Configuration
    API_TITLE: str = "FastAPI Application"
    API_DESCRIPTION: str = "Layered Monolith Architecture"
    API_VERSION: str = "1.0.0"
    DEBUG: bool = False

    # Database Configuration
    DATABASE_URL: str = "sqlite:///./test.db"

    # CORS Configuration
    ALLOWED_HOSTS: list = ["localhost", "127.0.0.1"]

    # Security
    SECRET_KEY: str = "your-secret-key-here-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    # Pydantic V2 Konfigurasi Baru
    model_config = SettingsConfigDict(
        env_file=".env", 
        case_sensitive=True,
        extra="ignore"  # Bagus untuk clean code agar tidak crash jika ada variabel lain di .env
    )


settings = Settings()