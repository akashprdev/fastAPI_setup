# FastAPI AI News

A FastAPI-based backend application built with Python, SQLAlchemy, PostgreSQL, Alembic, Pydantic, Ruff, and `uv`.

## Tech Stack

* **Python** 3.14+
* **FastAPI** — API framework
* **SQLAlchemy** — ORM
* **PostgreSQL** — Database
* **Alembic** — Database migrations
* **Pydantic** — Data validation and schemas
* **PyJWT** — JWT authentication
* **pwdlib + Argon2** — Password hashing
* **Ruff** — Linting and formatting
* **uv** — Python package and project management
* **Just** — Project command runner

## Project Setup

### 1. Clone the repository

```bash
git clone <repository-url>
cd fastapi-ai-news
```

### 2. Install `uv`

Follow the installation instructions from the official `uv` documentation:

https://docs.astral.sh/uv/

Verify:

```bash
uv --version
```

### 3. Install dependencies

```bash
uv sync
```

This will create the virtual environment and install the dependencies from `pyproject.toml`.

### 4. Environment Variables

Create a `.env` file in the project root.

Example:

```env
DATABASE_URL=postgresql+psycopg://postgres:password@localhost:5432/fastapi_ai_news
SECRET_KEY=your-secret-key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

Do not commit `.env` to Git.

Add it to `.gitignore`:

```gitignore
.env
```

## Running the Application

### Using Just

This project uses [`just`](https://github.com/casey/just) as a command runner.

Install `just` on:

#### macOS

```bash
brew install just
```

#### Linux

```bash
sudo apt install just
```

Or:

```bash
cargo install just
```

#### Windows

Using `winget`:

```powershell
winget install Casey.Just
```

Or using Chocolatey:

```powershell
choco install just
```

Verify:

```bash
just --version
```

### Available Commands

List all available commands:

```bash
just
```

Start the development server:

```bash
just dev
```

Run the production server:

```bash
just start
```

Run Ruff linting:

```bash
just lint
```

Automatically fix Ruff issues:

```bash
just lint-fix
```

Format the code:

```bash
just format
```

Check formatting:

```bash
just format-check
```

Run all code quality checks:

```bash
just check
```

Run tests:

```bash
just test
```

## Database

This project uses **Alembic** for database migrations.

### Create a migration

```bash
just db-migration "create users table"
```

Or directly:

```bash
uv run alembic revision --autogenerate -m "create users table"
```

### Apply migrations

```bash
just db-upgrade
```

Or:

```bash
uv run alembic upgrade head
```

### Roll back the last migration

```bash
just db-downgrade
```

Or:

```bash
uv run alembic downgrade -1
```

## Code Quality

Ruff is used for both linting and formatting.

Run linting:

```bash
just lint
```

Automatically fix lint issues:

```bash
just lint-fix
```

Format the project:

```bash
just format
```

Check formatting without modifying files:

```bash
just format-check
```

Run all checks:

```bash
just check
```

## API Documentation

Once the development server is running:

```bash
just dev
```

FastAPI provides interactive API documentation.

### Swagger UI

```text
http://127.0.0.1:8000/docs
```

### ReDoc

```text
http://127.0.0.1:8000/redoc
```

## Project Structure

```text
fastapi-ai-news/
├── app/
│   ├── core/
│   ├── models/
│   ├── routers/
│   ├── schemas/
│   ├── services/
│   └── main.py
├── migrations/
├── tests/
├── .env
├── .gitignore
├── justfile
├── pyproject.toml
├── README.md
└── uv.lock
```

## Development Workflow

After making changes, run:

```bash
just check
```

Then run the tests:

```bash
just test
```

For normal development:

```bash
just dev
```

For database changes:

```bash
just db-migration "describe your change"
just db-upgrade
```

## Cross-Platform Development

The project commands are designed to work across:

* Windows
* Linux
* macOS

The recommended workflow is to use `just` rather than platform-specific shell commands.

For example:

```bash
just dev
just lint
just format
just test
```
