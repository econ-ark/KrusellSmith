# Krusell and Smith (1998) REMARK
#
#   docker build -t krusellsmith .
#   docker run --rm -v "$PWD/results:/app/results" krusellsmith
#
# The executed notebook lands in ./results; mount ./baseline as well to keep the numbers and figures
# (-v "$PWD/baseline:/app/baseline"). Every Python package is pinned in uv.lock; uv downloads Python 3.12.

FROM python:3.12-slim-bookworm

COPY --from=ghcr.io/astral-sh/uv:0.8.13 /uv /uvx /usr/local/bin/

ENV UV_LINK_MODE=copy

WORKDIR /app

# Build the environment first, so that editing the notebook does not rebuild it
COPY pyproject.toml uv.lock .python-version README.md LICENSE setup_env.sh ./
COPY src/ src/
RUN ./setup_env.sh

COPY . .

CMD ["./reproduce.sh"]
