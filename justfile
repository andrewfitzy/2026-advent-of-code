
default:
    @just --list

# Sync virtual environment with lockfile
sync:
    UV_DEFAULT_INDEX=https://pypi.org/simple uv sync --locked

# Run linter and formatter checks
lint:
    UV_DEFAULT_INDEX=https://pypi.org/simple uv run ruff check .
    UV_DEFAULT_INDEX=https://pypi.org/simple uv run ruff format --check .

# Auto-fix lint issues and format code
fmt:
    UV_DEFAULT_INDEX=https://pypi.org/simple uv run ruff check --fix .
    UV_DEFAULT_INDEX=https://pypi.org/simple uv run ruff format .

# Run test suite
test:
    UV_DEFAULT_INDEX=https://pypi.org/simple TEST_ENV=local uv run pytest

# Install git hooks via prek
hooks-install:
    UV_DEFAULT_INDEX=https://pypi.org/simple uv run prek install

# Run all prek hooks across the repository
hooks-run:
    UV_DEFAULT_INDEX=https://pypi.org/simple uv run prek run --all-files
