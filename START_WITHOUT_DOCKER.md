# Running Without Docker

## Prerequisites

- Node.js 18+ installed
- Python 3.11+ installed
- PostgreSQL 15+ installed
- Redis installed

## Setup Steps

### 1. Backend Setup

```bash
# Navigate to backend
cd apps/api

# Install dependencies
pip install -e .

# Create .env file from .env.example
# Configure your database URL

# Run migrations
alembic upgrade head

# Seed data
python scripts/seed_data.py

# Start server
uvicorn src.main:app --reload
```

Backend will run on: http://localhost:8000

### 2. Frontend Setup

```bash
# Navigate to frontend
cd apps/web

# Install dependencies
npm install

# Start dev server
npm run dev
```

Frontend will run on: http://localhost:5173

### 3. Access the Application

- Web: http://localhost:5173
- API: http://localhost:8000
- Login: registrar@jbu.edu.ng / Password123!

## Note

You'll need to set up PostgreSQL and Redis databases separately when running without Docker.


