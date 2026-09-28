# One image for bot / analyzer / dashboard (docker-compose.yml, x-app).
# The repo is mounted at /repo at runtime, and the package is installed in editable mode from that
# same path, so code, templates and control/ changes are live without rebuilding. Rebuild only
# when pyproject.toml dependencies change: docker compose build dashboard
FROM python:3.13-slim

RUN apt-get update \
 && apt-get install -y --no-install-recommends git \
 && rm -rf /var/lib/apt/lists/* \
 && git config --system --add safe.directory /repo

WORKDIR /repo
COPY pyproject.toml ./
COPY src ./src
RUN pip install --no-cache-dir -e .

CMD ["tradelab", "--help"]
