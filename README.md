# Finance Data API

FastAPI service for financial data analytics.  
Implements CRUD for transactions and a summary report endpoint.

## 🔧 Stack
- Python 3.11, FastAPI, SQLAlchemy
- PostgreSQL
- Docker & Docker Compose

## 🚀 Run
```bash
docker compose up --build
# Open docs: http://localhost:8000/docs
```

## 📚 Endpoints
- `GET /health`
- `POST /transactions`
- `GET /transactions`
- `GET /reports/summary`
