# TradeLab images: one Dockerfile, two targets.
#
#   trader  The Trader: the small, deployable trading bot. Code and broker profiles are baked in, no git,
#           no repo; its journal lives in the /data volume. Its settings arrive from the Lab (PUT /bundle).
#           docker build --target trader -t tradelab-trader .          (the `trader` service of docker-compose.yml)
#
#   harvester  The WebHarvester's free research agents (OpenCode + its free models), one at a time. It mounts
#           only the WebHarvester repo (/work), the source (read-only) and OpenCode's login: no TradeLab repo,
#           no .env (docs/FREE_RESEARCH.md). Stdlib Python only.
#
#   lab     The Lab (default, last stage): the repo is mounted at /repo and the package is installed in
#           editable mode from that path, so code, templates and control/ changes are live without a
#           rebuild. Rebuild only when pyproject.toml dependencies change: docker compose build dashboard
#           It also carries the test tools, so the tests run in any Lab container (no separate tester).
FROM python:3.13-slim AS base
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1

# ---------------- the Trader ----------------
FROM base AS trader
WORKDIR /app
COPY pyproject.toml ./
COPY src ./src
RUN pip install --no-cache-dir . && rm -rf src build
COPY config ./config
RUN useradd --system --uid 10001 trader && mkdir /data && chown trader /data
USER trader
ENV TRADELAB_ROOT=/app TRADELAB_DATA=/data TRADER_HOST=0.0.0.0 TRADER_PORT=8787 TZ=UTC
VOLUME /data
EXPOSE 8787
HEALTHCHECK --interval=30s --timeout=10s --start-period=20s --retries=3 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8787/healthz', timeout=5)"
CMD ["tradelab", "trader", "serve"]

# ---------------- the WebHarvester ----------------
FROM base AS harvester
RUN apt-get update  && apt-get install -y --no-install-recommends git nodejs npm ca-certificates  && rm -rf /var/lib/apt/lists/*  && npm install -g opencode-ai@1.18.33 && npm cache clean --force  && git config --system --add safe.directory /work
ENV PYTHONPATH=/app/src
WORKDIR /work
# the OpenCode login comes from .env (OPENCODE_AUTH = auth.json in base64, scripts/opencode_auth_to_env.py): written
# back to auth.json, then dropped from the environment before the free agents run
CMD ["sh", "-c", "if [ -n \"$OPENCODE_AUTH\" ]; then mkdir -p /root/.local/share/opencode && printf %s \"$OPENCODE_AUTH\" | base64 -d > /root/.local/share/opencode/auth.json && chmod 600 /root/.local/share/opencode/auth.json; fi; unset OPENCODE_AUTH; exec python -m tradelab.research.harvester /work"]

# ---------------- the Lab ----------------
FROM base AS lab
RUN apt-get update \
 && apt-get install -y --no-install-recommends git \
 && rm -rf /var/lib/apt/lists/* \
 && git config --system --add safe.directory /repo
WORKDIR /repo
COPY pyproject.toml ./
COPY src ./src
RUN pip install --no-cache-dir -e ".[test]"            # the Lab + pytest: docker compose exec lab-sync pytest
CMD ["tradelab", "--help"]
