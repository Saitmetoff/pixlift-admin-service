# Pixlift Admin Service

Isolated admin panel backend service for Pixlift.

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Configure environment variables (see `.env.example`)

3. Run database migrations:
```bash
alembic upgrade head
```

4. Start the service:
```bash
python main.py
```

The service runs on port 8001.

## Testing

Run tests:
```bash
pytest
```

Run with coverage:
```bash
pytest --cov=. --cov-report=html
```

## Architecture

- `core/` - Configuration, auth, audit, error handling
- `domain/` - Business logic (identities, moderation)
- `infrastructure/` - External integrations (DB, audit log, IDP)
- `tests/` - Unit, integration, and property-based tests
