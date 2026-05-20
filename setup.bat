@echo off
echo ========================================
echo DROS Development Setup
echo ========================================
echo.

echo [1/4] Building Docker images...
docker-compose -f docker-compose.dev.yml build

echo.
echo [2/4] Starting services...
docker-compose -f docker-compose.dev.yml up -d

echo.
echo [3/4] Waiting for database...
timeout /t 10 /nobreak

echo.
echo [4/4] Running migrations and seeding...
docker-compose -f docker-compose.dev.yml exec -T api alembic revision --autogenerate -m "Initial schema"
docker-compose -f docker-compose.dev.yml exec -T api alembic upgrade head
docker-compose -f docker-compose.dev.yml exec -T api python scripts/seed_data.py

echo.
echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo API: http://localhost:8000
echo API Docs: http://localhost:8000/docs
echo Web: http://localhost:5173
echo.
echo Login: registrar@jbu.edu.ng
echo Password: Password123!
echo.
echo Run 'docker-compose -f docker-compose.dev.yml logs -f' to view logs
echo ========================================
