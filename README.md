# FastAPI 

A scalable FastAPI project with PostgreSQL, Docker, Adminer, JWT authentication, SQLAlchemy, Pydantic, Ruff, and centralized application structure.

## Prerequisites

Make sure you have the following installed:

* Python 3.14+
* Docker
* Docker Compose
* Just

## Project Setup

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd fastapi-ai-news
```

### 2. Create environment file

Create a `.env` file in the project root:

```env
APP_NAME=FastAPI AI News
APP_VERSION=1.0.0
DEBUG=true

POSTGRES_USER=postgres
POSTGRES_PASSWORD=Akash123
POSTGRES_DB=fastapi_ai_news
POSTGRES_HOST=db
POSTGRES_PORT=5432

SECRET_KEY=your-secret-key
ACCESS_TOKEN_EXPIRE_MINUTES=30
ALGORITHM=HS256
```

> Do not commit `.env` to Git. Add it to `.gitignore`.

## Docker Setup

Start the complete development environment:

```bash
just up
```

This starts:

* FastAPI
* PostgreSQL
* Adminer

### Build and start

If you have changed the Dockerfile or dependencies:

```bash
just up-build
```

### Stop containers

```bash
just down
```

### Restart containers

```bash
just restart
```

### Restart FastAPI only

```bash
just restart-api
```

### Check running containers

```bash
just ps
```

## Docker Logs

Watch all service logs:

```bash
just logs
```

Watch FastAPI logs:

```bash
just logs-api
```

Watch PostgreSQL logs:

```bash
just logs-db
```

Watch Adminer logs:

```bash
just logs-adminer
```

Show the last 100 FastAPI logs and continue watching:

```bash
just logs-api-tail
```

Press `Ctrl+C` to stop watching logs.

## Docker Shell

Open a shell inside the FastAPI container:

```bash
just shell
```

Open a PostgreSQL shell:

```bash
just db-shell
```

Open a shell using the FastAPI container directly:

```bash
just exec-api
```

## Rebuild Docker

Rebuild the Docker image:

```bash
just build
```

Rebuild without using Docker cache:

```bash
just build-no-cache
```

Rebuild and restart everything:

```bash
just rebuild
```

## Adminer

Adminer is available at:

```text
http://localhost:8080
```

Use the following credentials:

| Field    | Value                        |
| -------- | ---------------------------- |
| System   | PostgreSQL                   |
| Server   | `db`                         |
| Username | Value of `POSTGRES_USER`     |
| Password | Value of `POSTGRES_PASSWORD` |
| Database | Value of `POSTGRES_DB`       |

> When connecting from Adminer, use `db` as the server name, not `localhost`.

## FastAPI

The API is available at:

```text
http://localhost:8000
```

Swagger documentation:

```text
http://localhost:8000/docs
```

ReDoc:

```text
http://localhost:8000/redoc
```

## Development

The Docker development environment mounts the project directory into the container and uses FastAPI's development server with auto-reload.

This means changes to Python files are automatically detected.

```text
Edit code
   ↓
Docker volume detects change
   ↓
FastAPI detects change
   ↓
Application reloads
```

You don't need to rebuild the Docker image for normal Python code changes.

You only need to rebuild when changing dependencies, the Dockerfile, or other image-level configuration:

```bash
just up-build
```

## Ruff

Run Ruff:

```bash
ruff check .
```

Automatically fix linting issues:

```bash
ruff check . --fix
```

Format the project:

```bash
ruff format .
```

Check formatting without modifying files:

```bash
ruff format --check .
```

## Useful Just Commands

| Command               | Description                  |
| --------------------- | ---------------------------- |
| `just up`             | Start all services           |
| `just up-build`       | Build and start all services |
| `just down`           | Stop all services            |
| `just restart`        | Restart all services         |
| `just restart-api`    | Restart FastAPI              |
| `just ps`             | Show running containers      |
| `just logs`           | Watch all logs               |
| `just logs-api`       | Watch FastAPI logs           |
| `just logs-db`        | Watch PostgreSQL logs        |
| `just logs-adminer`   | Watch Adminer logs           |
| `just logs-api-tail`  | Watch last 100 FastAPI logs  |
| `just shell`          | Open FastAPI container shell |
| `just db-shell`       | Open PostgreSQL shell        |
| `just build`          | Build Docker images          |
| `just build-no-cache` | Build without cache          |
| `just rebuild`        | Rebuild and restart          |
| `just clean`          | Stop and remove containers   |
| `just reset`          | Reset Docker environment     |

## ⚠️ Database Reset

The following command deletes the PostgreSQL Docker volume:

```bash
just reset
```

This means **all local PostgreSQL data will be deleted**.

Use it only when you intentionally want a fresh database.

## Project Structure

```text
fastapi-ai-news/
├── app/
│   ├── core/
│   │   ├── config.py
│   │   ├── jwt.py
│   │   └── logging.py
│   ├── db/
│   ├── models/
│   ├── router/
│   │   └── v1/
│   ├── schemas/
│   ├── services/
│   └── main.py
├── tests/
├── .env
├── .dockerignore
├── .gitignore
├── compose.yaml
├── Dockerfile
├── Justfile
├── pyproject.toml
└── README.md
```
