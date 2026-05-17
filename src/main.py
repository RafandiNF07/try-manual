"""FastAPI application entry point"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.routing import APIRoute  # Tetap butuh ini untuk type hinting
from src.api.v1.endpoints import health
from src.core.config import settings
from src.core.constants import API_V1_PREFIX
from src.api.v1.endpoints import users 


# 1. Buat fungsi pembersih otomatis
def simplify_operation_id(route: APIRoute) -> str:
    """Memaksa FastAPI hanya menggunakan nama fungsi Python sebagai ID di Swagger"""
    return route.name


# 2. Pasang fungsi di dalam konfigurasi FastAPI
app = FastAPI(
    title=settings.API_TITLE,
    description=settings.API_DESCRIPTION,
    version=settings.API_VERSION,
    debug=settings.DEBUG,
    generate_unique_id_function=simplify_operation_id,  # <- Cukup pasang di sini sekali saja
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_HOSTS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 3. Include semua router kamu di bawah sini (Bebas urutan, semua otomatis bersih)
app.include_router(health.router, prefix=API_V1_PREFIX)
app.include_router(users.router, prefix=API_V1_PREFIX) # Contoh router masa depan

if __name__ == "__main__":
    import uvicorn

    uvicorn.run("src.main:app", host="0.0.0.0", port=8000, reload=settings.DEBUG)