"""
Comprehensive guide for the FastAPI Layered Monolith Architecture

DIRECTORY STRUCTURE OVERVIEW:
============================
```
src/
├── core/                    # Core utilities and configuration
│   ├── config.py            # Application settings and environment variables
│   ├── security.py          # Security utilities (auth, password hashing, JWT)
│   └── constants.py         # Application constants
│
├── api/                     # API Layer (Presentation)
│   ├── v1/
│   │   ├── endpoints/       # Route handlers grouped by feature
│   │   │   ├── health.py    # Health check endpoint
│   │   │   ├── users.py     # User endpoints
│   │   │   └── items.py     # Item endpoints
│   │   └── dependencies.py  # API-specific dependencies
│   └── v2/                  # Future API versions
│
├── services/                # Service Layer (Business Logic)
│   ├── user_service.py      # User business logic
│   ├── item_service.py      # Item business logic
│   └── base_service.py      # Base service class
│
├── repositories/            # Data Access Layer
│   ├── base_repository.py   # Generic CRUD operations
│   ├── user_repository.py   # User data access
│   └── item_repository.py   # Item data access
│
├── models/                  # Data Models
│   ├── schemas/             # Pydantic validation schemas
│   │   ├── base.py
│   │   ├── user.py
│   │   └── item.py
│   └── db/                  # SQLAlchemy ORM models
│       ├── user.py
│       └── item.py
│
├── database/                # Database Configuration
│   ├── base.py              # SQLAlchemy setup and engine
│   ├── session.py           # Session management
│   └── migrations/          # Alembic migrations
│
├── exceptions/              # Custom Exceptions
│   ├── base_exception.py    # Base exception class
│   ├── user_exceptions.py   # User-specific exceptions
│   └── item_exceptions.py   # Item-specific exceptions
│
├── middleware/              # Middleware and Interceptors
│   ├── error_handler.py     # Global error handling
│   └── auth_middleware.py   # Authentication middleware
│
├── utils/                   # Utility Functions
│   ├── validators.py        # Data validation helpers
│   ├── formatters.py        # Response formatting
│   └── helpers.py           # General helper functions
│
├── logs/                    # Logging Configuration
│   ├── __init__.py
│   └── logger.py            # Logger setup
│
└── main.py                  # Application entry point

tests/
├── unit/                    # Unit tests
├── integration/             # Integration tests
├── fixtures/                # Test fixtures and sample data
└── conftest.py              # Pytest configuration
```
LAYER RESPONSIBILITIES:
======================

1. API LAYER (src/api/)
   - Handles HTTP requests and responses
   - Route definition and endpoint logic
   - Request validation and response formatting
   - Dependency injection for services

2. SERVICE LAYER (src/services/)
   - Contains all business logic
   - Orchestrates data access and processing
   - Handles business rule validation
   - Independent from HTTP concerns

3. REPOSITORY LAYER (src/repositories/)
   - Abstracts database operations
   - Generic CRUD operations
   - Supports easy testing and mocking
   - Centralizes database queries

4. MODEL LAYER (src/models/)
   - Domain models: Core business entities
   - Schemas: Pydantic validation models
   - DB Models: SQLAlchemy ORM mappings

WORKFLOW EXAMPLE:
================

Request Flow:
1. HTTP Request → API Endpoint (src/api/v1/endpoints/user.py)
2. Endpoint → Service (src/services/user_service.py)
3. Service → Repository (src/repositories/user_repository.py)
4. Repository → Database
5. Response flows back through layers

BEST PRACTICES:
===============

1. SEPARATION OF CONCERNS
   - Each layer has a single responsibility
   - No direct database queries in API layer
   - No HTTP concerns in service/data layers

2. DEPENDENCY INJECTION
   - Inject repositories into services
   - Inject services into endpoints
   - Use FastAPI Depends() for injection

3. ERROR HANDLING
   - Use custom exceptions for business logic errors
   - Handle exceptions at API layer
   - Log all errors

4. VALIDATION
   - Use Pydantic schemas for request validation
   - Validate business logic in services
   - Use utility validators for common checks

5. TESTING
   - Mock repositories in service tests
   - Mock services in API tests
   - Use fixtures for test data

EXAMPLE: CREATING A NEW FEATURE
================================

1. Create schema in src/models/schemas/user.py
2. Create ORM model in src/models/db/user.py
3. Create repository in src/repositories/user_repository.py
4. Create service in src/services/user_service.py
5. Create endpoint in src/api/v1/endpoints/user.py
6. Write tests in tests/

SETUP AND RUNNING (with uv):
============================

1. Install dependencies:
   uv sync --all-groups

2. Create .env file from .env.example:
   cp .env.example .env

3. Run migrations (when using Alembic):
   uv run alembic upgrade head

4. Run the application:
   uv run uvicorn src.main:app --reload
   or
   uv run python -m src.main

5. Run tests:
   uv run pytest

6. API documentation (automatic):
   http://localhost:8000/docs (Swagger UI)
   http://localhost:8000/redoc (ReDoc)
"""
