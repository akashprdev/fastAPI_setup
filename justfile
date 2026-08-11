# List available commands
default:
    @just --list

# Run FastAPI development server
dev:
    uv run fastapi dev app/main.py

# Run FastAPI production server
start:
    uv run fastapi run app/main.py


# Run Ruff linting
lint:
    uv run ruff check .

# Fix Ruff issues
lint-fix:
    uv run ruff check . --fix

# Format code
format:
    uv run ruff format .

# Check formatting
format-check:
    uv run ruff format --check .

# Run all code quality checks
check:
    uv run ruff check .
    uv run ruff format --check .

# Run tests
test:
    uv run pytest

# Start all services
up:
    docker compose up -d

# Start all services and rebuild
up-build:
    docker compose up -d --build

# Stop all services
down:
    docker compose down

# Stop all services and remove volumes
down-volumes:
    docker compose down -v

# Restart all services
restart:
    docker compose restart

# Restart FastAPI
restart-api:
    docker compose restart api

# Build Docker images
build:
    docker compose build

# Show FastAPI logs
logs:
    docker compose logs -f api

# Remove stopped containers, networks, images and cache
clean:
    docker compose down --remove-orphans

db-upgrade:
    uv run alembic upgrade head

db-migration message:
    uv run alembic revision --autogenerate -m "{{message}}"

db-downgrade:
    uv run alembic downgrade -1

