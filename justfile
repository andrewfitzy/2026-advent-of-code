
default:
    @just --list

# Sync virtual environment with lockfile
sync:
    UV_DEFAULT_INDEX=https://pypi.org/simple uv sync --locked

# Run linter and formatter checks
lint:
    uv run ruff check .
    uv run ruff format --check .

# Auto-fix lint issues and format code
fmt:
    uv run ruff check --fix .
    uv run ruff format .

# Run test suite
test:
    TEST_ENV=local uv run pytest

# Install git hooks via prek
hooks-install:
    uv run prek install

# Run all prek hooks across the repository
hooks-run:
    uv run prek run --all-files
