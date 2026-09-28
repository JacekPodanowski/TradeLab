# Test runner: Python 3.13 + the MT5 client that matches the mt5 image (marlonsc/mt5-docker).
# The client requires Python >=3.13,<3.14, so tests run here instead of on the Windows Python.
FROM python:3.13-slim

RUN apt-get update \
 && apt-get install -y --no-install-recommends git \
 && rm -rf /var/lib/apt/lists/*

# Pinned commit of github.com/marlonsc/mt5linux (master, 2026-09-28) for reproducible tests.
ARG MT5LINUX_REF=6e84912a53417d5172657347b18f3dbfb2644754
RUN pip install --no-cache-dir pytest pyyaml \
    httpx fastapi uvicorn jinja2 python-multipart argon2-cffi \
    "git+https://github.com/marlonsc/mt5linux.git@${MT5LINUX_REF}"

WORKDIR /repo
CMD ["pytest", "tests/live", "-m", "live"]
