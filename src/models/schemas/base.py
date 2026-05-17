"""Base schema"""

from datetime import datetime
from pydantic import BaseModel, ConfigDict


class BaseSchema(BaseModel):
    """Base schema dengan konfigurasi bawaan untuk seluruh response"""

    # Konfigurasi Pydantic V2 untuk membaca dari objek SQLAlchemy
    model_config = ConfigDict(from_attributes=True)


class TimestampMixin(BaseModel):
    """Mixin untuk menambahkan field waktu otomatis ke skema lain"""

    # Menggunakan sintaks modern Python 3.10+ pengganti Optional
    created_at: datetime | None = None
    updated_at: datetime | None = None