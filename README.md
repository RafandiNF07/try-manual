# FastAPI Backend - Layered Monolith Architecture

Backend application built with FastAPI menggunakan layered monolith architecture dengan dependencies management menggunakan `uv`.

## Struktur Arsitektur

Aplikasi ini mengikuti **Layered Monolith Architecture** dengan pemisahan yang jelas antara layer:

- **API Layer** (`src/api/v1/endpoints/`) - HTTP endpoints & routing
- **Service Layer** (`src/services/`) - Business logic
- **Repository Layer** (`src/repositories/`) - Data access abstraction
- **Model Layer** (`src/models/`) - Domain models, schemas, & ORM models
- **Core Layer** (`src/core/`) - Configuration, security, constants
- **Database Layer** (`src/database/`) - Database connection & session management

Untuk detail lengkap, lihat [ARCHITECTURE.md](./ARCHITECTURE.md)

## Requirements

- Python 3.11+
- `uv` package manager ([Install uv](https://docs.astral.sh/uv/getting-started/installation/))

## Quick Start

### 1. Clone & Setup Project

```bash
cd /home/rafa/Kuliah/WebPrograming/belajar_mandiri
```

### 2. Install Dependencies dengan uv

```bash
# Install semua dependencies
uv sync

# Install dengan dev dependencies
uv sync --all-groups
```

### 3. Setup Environment Variables

```bash
# Copy template environment
cp .env.example .env

# Edit .env sesuai kebutuhan Anda
# Minimal: pastikan DATABASE_URL sudah benar
```

### 4. Jalankan Aplikasi

```bash
# Run dengan uvicorn
uv run uvicorn src.main:app --reload

# Atau gunakan Python module
uv run python -m src.main
```

Aplikasi akan berjalan di `http://localhost:8000`

### 5. Akses Documentation

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **OpenAPI Schema**: http://localhost:8000/openapi.json

## Development

### Running Tests

```bash
# Run semua tests
uv run pytest

# Run dengan verbose
uv run pytest -v

# Run hanya unit tests
uv run pytest tests/unit/

# Run hanya integration tests
uv run pytest tests/integration/

# Run dengan coverage
uv run pytest --cov=src tests/
```

### Code Formatting & Linting

```bash
# Lint dan format dengan Ruff
uv run ruff check src/ tests/
uv run ruff format src/ tests/

# Type checking dengan mypy
uv run mypy src/

# Lint dengan ruff
uv run ruff check src/ tests/
```

### Database Migrations (Alembic)

```bash
# Create new migration
uv run alembic revision --autogenerate -m "migration message"

# Apply migrations
uv run alembic upgrade head

# Revert last migration
uv run alembic downgrade -1
```

## File Structure

```
.
├── src/
│   ├── api/v1/endpoints/        # API routes
│   ├── services/                # Business logic
│   ├── repositories/            # Data access layer
│   ├── models/
│   │   ├── domain/              # Domain models
│   │   ├── schemas/             # Pydantic schemas
│   │   └── db/                  # SQLAlchemy ORM
│   ├── core/                    # Config, security, constants
│   ├── database/                # Database setup
│   ├── exceptions/              # Custom exceptions
│   ├── middleware/              # Middleware & error handlers
│   ├── utils/                   # Utilities
│   ├── logs/                    # Logging
│   └── main.py                  # Application entry point
├── tests/
│   ├── unit/                    # Unit tests
│   ├── integration/             # Integration tests
│   ├── fixtures/                # Test fixtures
│   └── conftest.py              # Pytest configuration
├── pyproject.toml               # Project metadata & dependencies
├── .env.example                 # Environment variables template
├── ARCHITECTURE.md              # Architecture documentation
└── README.md                    # This file
```

## Configuration

### Environment Variables

Lihat `.env.example` untuk referensi lengkap. Key variables:

- `DATABASE_URL` - Database connection string
- `DEBUG` - Debug mode (True/False)
- `SECRET_KEY` - Secret key untuk JWT tokens
- `ALGORITHM` - JWT algorithm (default: HS256)
- `ACCESS_TOKEN_EXPIRE_MINUTES` - Token expiration time

## Common Tasks

### Add New Endpoint

1. Create schema di `src/models/schemas/`
2. Create repository di `src/repositories/` (jika perlu database access)
3. Create service di `src/services/` (business logic)
4. Create endpoint di `src/api/v1/endpoints/`
5. Include router di `src/main.py`

### Add New Dependencies

```bash
# Add runtime dependency
uv add package-name

# Add dev dependency
uv add --group dev package-name

# Update dependencies
uv sync
```

## Troubleshooting

### ModuleNotFoundError

Pastikan sudah menjalankan `uv sync` untuk install dependencies.

### Database Error

- Pastikan `DATABASE_URL` di `.env` sudah benar
- Untuk SQLite: file akan otomatis dibuat
- Untuk PostgreSQL: pastikan server sudah running

### Port Already in Use

```bash
# Gunakan port lain
uv run uvicorn src.main:app --reload --port 8001
```

## Best Practices

1. **Separation of Concerns** - Setiap layer punya tanggung jawab spesifik
2. **Dependency Injection** - Gunakan FastAPI `Depends()` untuk injection
3. **Error Handling** - Custom exceptions untuk business logic errors
4. **Validation** - Validasi di setiap layer
5. **Testing** - Unit tests untuk services, integration tests untuk APIs
6. **Logging** - Gunakan logger untuk tracking & debugging
7. **Security** - Validasi input, hash passwords, gunakan JWT untuk auth

## Additional Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [SQLAlchemy Documentation](https://docs.sqlalchemy.org/)
- [Pydantic Documentation](https://docs.pydantic.dev/)
- [uv Documentation](https://docs.astral.sh/uv/)

## License

[Your License Here]
