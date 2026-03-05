FROM python:3.12-slim AS base

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

RUN apt update && \
    apt upgrade -y && \
    apt install curl -y &&\
    rm -rf /var/lib/apt/lists/*


FROM base AS builder
WORKDIR /app

COPY ./pyproject.toml ./uv.lock ./

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --frozen --no-install-project --no-dev




FROM base AS dev
WORKDIR /app

COPY --from=builder /app/.venv/ /app/.venv/

COPY ./pyproject.toml ./uv.lock ./

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --frozen --no-install-project

ENV PATH="/app/.venv/bin:$PATH"

# source code will be mount in docker compose for hot reload
CMD ["fastapi", "dev", "app/main.py", "--reload", "--host", "0.0.0.0", "--port", "8000"]





FROM base AS prod
WORKDIR /app

COPY --from=builder /app/.venv/ /app/.venv/

COPY ./app /app/app

ENV PATH="/app/.venv/bin:$PATH"

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "4"]