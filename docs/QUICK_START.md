# Quick Start Guide

## Prerequisites

- Docker and Docker Compose installed
- Make utility (optional but recommended)
- Git

## Setup

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd smartregistrar
   ```

2. **Start the development environment**:
   ```bash
   make dev
   ```

   This will:
   - Build Docker images
   - Start all services (PostgreSQL, Redis, API, Web, Worker)
   - Run database migrations
   - Seed initial data

3. **Access the application**:
   - **API**: http://localhost:8000
   - **API Docs**: http://localhost:8000/docs
   - **Web**: http://localhost:5173

## Default Login Credentials

| Role | Email | Password |
|------|-------|----------|
| Registrar | registrar@jbu.edu.ng | Password123! |
| Deputy Registrar | deputy@jbu.edu.ng | Password123! |
| Secretary | secretary@jbu.edu.ng | Password123! |
| Admissions | admissions@jbu.edu.ng | Password123! |
| Exams | exams@jbu.edu.ng | Password123! |
| HR | hr@jbu.edu.ng | Password123! |
| ICT | ict@jbu.edu.ng | Password123! |
| Student | student@jbu.edu.ng | Password123! |

## Common Commands

```bash
# Start services
make up

# Stop services
make down

# View logs
make logs

# Run migrations
make migrate

# Seed data
make seed

# Run tests
make test

# Run linters
make lint

# Clean everything
make clean
```

## Project Structure

```
smartregistrar/
├── apps/
│   ├── api/          # FastAPI backend
│   └── web/          # React frontend
├── docker-compose.dev.yml
├── Makefile
└── README.md
```

## Development

### Backend

The backend is located in `apps/api/` and uses:
- FastAPI for the web framework
- SQLAlchemy for ORM
- PostgreSQL for the database
- Alembic for migrations

### Frontend

The frontend is located in `apps/web/` and uses:
- React 18 with TypeScript
- Vite for building
- TailwindCSS for styling
- React Query for data fetching

## Troubleshooting

### Port conflicts

If ports 8000 or 5173 are in use, modify `docker-compose.dev.yml` to use different ports.

### Database connection issues

Ensure PostgreSQL is running and check the connection string in `.env`.

### Migration errors

If migrations fail, try:
```bash
make down
make clean
make dev
```

## Next Steps

- Read the [User Guide](USER_GUIDE.md) for role-specific instructions
- Read the [Admin Guide](ADMIN_GUIDE.md) for deployment and configuration
- Check the API documentation at http://localhost:8000/docs

## Support

For issues or questions, contact SMAT Concept & Innovative Solutions Ltd.

