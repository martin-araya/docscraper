# syntax=docker/dockerfile:1.7
#
# Multi-stage Dockerfile for docscraper (Fase 36).
#
# Targets:
#   * ``runtime`` (default) — runs the Robyn API on port 8080.
#   * ``runtime-worker`` — runs ``docscraper worker`` for a worker pod.
#
# Build (from the repo root):
#   docker build -t docscraper:latest --target runtime .
#   docker build -t docscraper-worker:latest --target runtime-worker .
#
# Both targets use the same ``runtime`` base so a single image can
# serve either role (entrypoint is overridable via the compose file).

ARG PYTHON_VERSION=3.12
ARG UV_VERSION=0.5

# ---------------------------------------------------------------------------
# Stage 1: builder — install dependencies into a clean venv.
# ---------------------------------------------------------------------------
FROM ghcr.io/astral-sh/uv:${UV_VERSION}-python${PYTHON_VERSION}-bookworm AS builder

ENV UV_LINK_MODE=copy \
    UV_COMPILE_BYTECODE=1 \
    UV_PYTHON_DOWNLOADS=never \
    PYTHONDONTWRITEBYTECODE=1

WORKDIR /app

# Copy the lockfile first to maximise layer caching.
COPY pyproject.toml uv.lock .python-version ./

# The Rust extension is a workspace member; copy its manifest so uv
# can resolve the path dep without copying the whole source tree.
COPY crates/ ./crates/
COPY Cargo.toml Cargo.lock ./

# Install the project + the optional Rust extension. Caching the
# download step keeps repeated builds fast.
RUN --mount=type=cache,target=/root/.cache/uv \
    --mount=type=cache,target=/root/.cargo/registry \
    --mount=type=cache,target=/root/.cargo/git \
    uv sync --frozen --no-dev --extra rust --no-install-project

# Now copy the application source and install it.
COPY LICENSE README.md ./
COPY src/ ./src/
COPY tests/ ./tests/
COPY bench/ ./bench/
COPY configs/ ./configs/
COPY docs/ ./docs/

RUN --mount=type=cache,target=/root/.cache/uv \
    --mount=type=cache,target=/root/.cargo/registry \
    --mount=type=cache,target=/root/.cargo/git \
    uv sync --frozen --no-dev --extra rust

# ---------------------------------------------------------------------------
# Stage 2: runtime — slim image with the prebuilt venv.
# ---------------------------------------------------------------------------
FROM python:${PYTHON_VERSION}-slim-bookworm AS runtime

# Non-root user. UID 1000 matches the typical ``node``/``app`` UIDs
# used by common container orchestrators.
RUN groupadd --system --gid 1000 app \
    && useradd --system --uid 1000 --gid app --home /app --shell /bin/bash app \
    && apt-get update \
    && apt-get install -y --no-install-recommends ca-certificates curl \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

ENV PATH="/app/.venv/bin:${PATH}" \
    PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1

# Copy the venv + project files from the builder.
COPY --from=builder --chown=app:app /app /app

USER app

# Default data directory; mount a volume in compose / k8s.
RUN mkdir -p /app/.data /app/out
VOLUME ["/app/.data", "/app/out"]

# Default API port (matches ``Settings.api_port``).
EXPOSE 8080

# Liveness check — must match the Robyn ``/health`` route.
HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
    CMD ["python", "-c", "import urllib.request, sys; \
sys.exit(0 if urllib.request.urlopen('http://127.0.0.1:8080/health', timeout=2).status == 200 else 1)"]

# ``ENTRYPOINT`` runs the CLI; ``CMD`` is the default subcommand.
ENTRYPOINT ["python", "-m", "docscraper"]
CMD ["serve", "--host", "0.0.0.0", "--port", "8080", "--allow-public-bind"]

# ---------------------------------------------------------------------------
# Stage 3: worker — same image, different default command.
# ---------------------------------------------------------------------------
FROM runtime AS runtime-worker

# Override the default command so ``docker run docscraper-worker``
# boots a worker without arguments.
ENTRYPOINT ["python", "-m", "docscraper"]
CMD ["worker", "--concurrency", "4"]
