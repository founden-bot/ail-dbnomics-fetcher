default:
    @just --list --justfile {{justfile()}}

[parallel]
check: check-format lint check-types

check-format:
    uv run ruff format --check

check-types:
    uv run basedpyright

format:
    uv run ruff format

lint *args:
    uv run ruff check {{ args }}

lint-fix:
    uv run ruff check --fix-only
