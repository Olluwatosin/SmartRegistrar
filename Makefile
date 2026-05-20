.PHONY: help dev migrate seed test lint clean build up down restart logs shell-api shell-web

help:
	@echo "Available commands:"
	@echo "  make dev       - Start all services (API, web, worker, db, redis)"
	@echo "  make build     - Build Docker images"
	@echo "  make up        - Start services"
	@echo "  make down      - Stop services"
	@echo "  make restart   - Restart services"
	@echo "  make logs      - Show logs"
	@echo "  make migrate   - Run database migrations"
	@echo "  make seed      - Seed database with sample data"
	@echo "  make test      - Run all tests"
	@echo "  make lint      - Run linters"
	@echo "  make clean     - Clean up artifacts"
	@echo "  make shell-api - Open shell in API container"
	@echo "  make shell-web - Open shell in web container"

dev: build up migrate seed
	@echo "Development environment ready. API: http://localhost:8000, Web: http://localhost:5173"

build:
	docker-compose -f docker-compose.dev.yml build

up:
	docker-compose -f docker-compose.dev.yml up -d

down:
	docker-compose -f docker-compose.dev.yml down

restart:
	docker-compose -f docker-compose.dev.yml restart

logs:
	docker-compose -f docker-compose.dev.yml logs -f

migrate:
	docker-compose -f docker-compose.dev.yml exec api alembic upgrade head

migrate-create:
	@read -p "Migration message: " msg; \
	docker-compose -f docker-compose.dev.yml exec api alembic revision --autogenerate -m "$$msg"

seed:
	docker-compose -f docker-compose.dev.yml exec api python scripts/seed_data.py

test:
	docker-compose -f docker-compose.dev.yml exec api pytest
	docker-compose -f docker-compose.dev.yml exec web npm test -- --run

lint:
	docker-compose -f docker-compose.dev.yml exec api ruff check . && black --check . && isort --check .
	docker-compose -f docker-compose.dev.yml exec web npm run lint

lint-fix:
	docker-compose -f docker-compose.dev.yml exec api ruff check --fix . && black . && isort .
	docker-compose -f docker-compose.dev.yml exec web npm run lint:fix

clean:
	docker-compose -f docker-compose.dev.yml down -v
	docker system prune -f

shell-api:
	docker-compose -f docker-compose.dev.yml exec api /bin/bash

shell-web:
	docker-compose -f docker-compose.dev.yml exec web /bin/bash

