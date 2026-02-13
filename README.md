# Backend - SaaS Platform API

FastAPI backend with modular architecture.

## Project Structure

```
backend/
├── app/
│   ├── main.py              # FastAPI app instance, startup/shutdown events
│   ├── core/
│   │   ├── config.py        # Configuration variables (DB URL, secrets, tokens)
│   │   ├── security.py      # JWT auth helpers, password hashing
│   │   └── utils.py         # Generic helper functions
│   ├── models/
│   │   └── item.py          # Data models (currently in-memory, ready for ORM)
│   ├── schemas/
│   │   ├── item.py          # Pydantic models (request/response validation)
│   │   └── health.py        # Health check schemas
│   ├── services/
│   │   └── item_service.py  # Business logic, DB operations
│   ├── routers/
│   │   ├── items.py         # Item API endpoints
│   │   └── health.py        # Health check endpoints
│   └── db/
│       ├── database.py      # DB connection / session setup (ready for ORM)
│       └── init_db.py       # Optional: initial DB seeding
├── requirements.txt         # Backend dependencies
├── .env                     # Environment variables (not in git)
├── .env.example            # Example environment variables
└── run.py                  # Entry point for running the app
```

## Setup

1. **Create virtual environment:**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

3. **Configure environment variables:**
```bash
cp .env.example .env
# Edit .env with your settings
```

4. **Run the application:**
```bash
# Option 1: Using run.py
python run.py

# Option 2: Using uvicorn directly
uvicorn app.main:app --reload

# Option 3: Using python -m
python -m uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`
API documentation at `http://localhost:8000/docs`

## Architecture

### Core (`app/core/`)
- **config.py**: Centralized configuration using Pydantic Settings
- **security.py**: JWT token creation/verification, password hashing
- **utils.py**: Utility functions for responses, pagination, etc.

### Models (`app/models/`)
- Data models (currently in-memory storage)
- Ready to be replaced with SQLAlchemy/Tortoise ORM models

### Schemas (`app/schemas/`)
- Pydantic models for request/response validation
- Separate schemas for create, update, and response

### Services (`app/services/`)
- Business logic layer
- Handles data operations and validation
- Separates business logic from API routes

### Routers (`app/routers/`)
- API endpoint definitions
- Thin layer that calls services
- Handles HTTP-specific concerns

### Database (`app/db/`)
- Database connection setup
- Ready for SQLAlchemy or Tortoise ORM integration

## API Endpoints

### Health
- `GET /api/health` - Health check

### Items
- `GET /api/items` - Get all items
- `GET /api/items/{id}` - Get item by ID
- `POST /api/items` - Create new item
- `PUT /api/items/{id}` - Update item
- `DELETE /api/items/{id}` - Delete item

## Environment Variables

See `.env.example` for all available configuration options.

Key variables:
- `SECRET_KEY`: Secret key for JWT tokens (change in production!)
- `CORS_ORIGINS`: Allowed CORS origins (comma-separated)
- `DATABASE_URL`: Database connection string
- `DEBUG`: Enable debug mode

## Development

### Adding a New Feature

1. **Create schema** in `app/schemas/`
2. **Create model** in `app/models/` (or use existing)
3. **Create service** in `app/services/`
4. **Create router** in `app/routers/`
5. **Register router** in `app/main.py`

### Database Migration (Future)

When ready to add a database:
1. Update `app/models/` with ORM models
2. Update `app/db/database.py` with connection setup
3. Update `app/services/` to use database sessions
4. Run migrations

## Testing

```bash
# Install test dependencies
pip install pytest pytest-asyncio httpx

# Run tests
pytest
```

## Production Deployment

1. Set `DEBUG=False` in `.env`
2. Change `SECRET_KEY` to a secure random string
3. Configure proper `DATABASE_URL`
4. Set up proper CORS origins
5. Use a production ASGI server (e.g., Gunicorn with Uvicorn workers)

```bash
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker
```
