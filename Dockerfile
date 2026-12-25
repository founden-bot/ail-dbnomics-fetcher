FROM python:3.14-slim-trixie

COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/uv

# - Silence uv complaining about not being able to use hard links,
# - tell uv to byte-compile packages for faster application startups,
# - prevent uv from accidentally downloading isolated Python builds,
# - pick the Python inside the venv (created later),
# - and finally declare `/app` as the target for `uv sync`.
ENV PATH=/app/.venv/bin:$PATH \
    PYTHONUNBUFFERED=1 \
    UV_COMPILE_BYTECODE=1 \
    UV_PYTHON_DOWNLOADS=never \
    UV_PYTHON=python3.14

RUN apt-get update -qy \
    && apt-get install -qyy --no-install-recommends --no-install-suggests \
    # required by dbnomics-toolbox
    dos2unix git jq libmagic1 xmlindent \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/* /tmp/* /var/tmp/*

WORKDIR /app

COPY pyproject.toml uv.lock README.md LICENSE.md .python-version /app/
RUN --mount=type=cache,target=/root/.cache \
    uv sync --locked --no-dev --no-install-project

COPY src /app/src
COPY convert.py download.py /app/
RUN --mount=type=cache,target=/root/.cache \
    uv sync --locked --no-dev

RUN python -V ; \
    python -Im site ; \
    python -Ic 'import ail_fetcher'

ENTRYPOINT ["python"]
