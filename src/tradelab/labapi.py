"""The `lab-api`: what the PC's panel reads and writes on the VPS Lab (docs/VPS.md, phase 3; IDEAS.md I-022).

A small FastAPI service in the Lab's own container (the `lab-api` compose service, profile `vps`), reachable on the
Tailscale link only, never public. It adds no logic: it runs the panel's own functions on the Lab's files and
returns the result.

  POST /v1/source/<method>   a method of the panel's data source (dashboard/api.py AnalyzerSource): status, review,
                             decide (the Review buttons write control/portfolio.yaml here) ...
  POST /v1/call/<name>       one of dashboard/lab_pages.py CALLS: the Research, Formations, Trader and WebHarvester
                             pages' data and their writes (Sleep / meditation, windows, Run next, Trader buttons)
  GET  /healthz              no token: the container's healthcheck

Body: {"args": [...], "kwargs": {...}} in labrpc's JSON; the answer is {"result": ...}, or HTTP 409 with
{"error": <class name>, "detail": ...} for an error the panel handles. Every other path needs the token
(`Authorization: Bearer $LAB_TOKEN`); with no LAB_TOKEN set the service refuses to start. The token is the one every
service on the private link shares (the PC helper's too, T-88); the port is LAB_API_PORT (7778).
"""
from __future__ import annotations

import hmac
import logging
import os
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.concurrency import run_in_threadpool
from fastapi.responses import JSONResponse, PlainTextResponse, Response

from . import labrpc
from .dashboard import lab_pages
from .dashboard.api import AnalyzerSource

log = logging.getLogger("tradelab.labapi")

# the data source's methods the panel may call (everything else is refused)
SOURCE_METHODS = frozenset({
    "status", "overview", "equity", "daily", "leaderboard", "fit", "flags", "positions", "families", "backtests",
    "traded_versions", "trading", "trades", "trade_options", "trade", "agent", "health", "review", "decide",
})


def token_from_env(env=os.environ) -> str:
    return (env.get("LAB_TOKEN") or "").strip()


def create_app(root: Path | None = None, data: Path | None = None, token: str | None = None, source=None) -> FastAPI:
    token = token_from_env() if token is None else token
    if not token:
        raise RuntimeError("LAB_TOKEN is not set: the lab-api refuses to run without a token (docs/VPS.md)")
    root = Path(root or os.environ.get("TRADELAB_ROOT") or Path.cwd())
    data = Path(data) if data else root / "data"
    source = source or AnalyzerSource(root)
    app = FastAPI(title="TradeLab lab-api", docs_url=None, redoc_url=None, openapi_url=None)

    @app.middleware("http")
    async def guard(request: Request, call_next):
        if request.url.path == "/healthz":
            return await call_next(request)
        scheme, _, given = (request.headers.get(labrpc.TOKEN_HEADER) or "").partition(" ")
        if scheme.lower() != "bearer" or not hmac.compare_digest(given.strip().encode(), token.encode()):
            return JSONResponse({"detail": "token required"}, status_code=401)
        return await call_next(request)

    @app.get("/healthz", response_class=PlainTextResponse)
    def healthz():
        return "ok"

    errors = None

    async def run(request: Request, fn):
        nonlocal errors
        body = labrpc.loads(await request.body() or b"{}")
        args, kwargs = body.get("args") or [], body.get("kwargs") or {}
        try:
            result = await run_in_threadpool(fn, *args, **kwargs)
        except TypeError as e:
            return JSONResponse({"error": "ValueError", "detail": f"bad arguments: {e}"}, status_code=409)
        except Exception as e:                          # noqa: BLE001  only the errors the panel handles are passed on
            errors = errors or labrpc.error_classes()
            if type(e).__name__ in errors and isinstance(e, errors[type(e).__name__]):
                return JSONResponse({"error": type(e).__name__, "detail": str(e)}, status_code=409)
            log.exception("lab-api call failed")
            return JSONResponse({"error": "RuntimeError", "detail": f"{type(e).__name__}: {e}"}, status_code=500)
        return Response(labrpc.dumps({"result": result}), media_type="application/json")

    @app.post("/v1/source/{method}")
    async def source_call(request: Request, method: str):
        if method not in SOURCE_METHODS:
            return JSONResponse({"detail": f"unknown method {method}"}, status_code=404)
        return await run(request, getattr(source, method))

    @app.post("/v1/call/{name}")
    async def lab_call(request: Request, name: str):
        if name not in lab_pages.CALLS:
            return JSONResponse({"detail": f"unknown call {name}"}, status_code=404)
        return await run(request, lambda *a, **k: lab_pages.CALLS[name](root, data, *a, **k))

    return app


def serve(host: str, port: int) -> int:
    """The service: like the panel, it exits on new src/ from main and Docker starts it on the new code (else a new
    call, e.g. `pull_now`, stays unknown here until someone restarts it)."""
    import threading

    import uvicorn

    from .codeversion import CodeWatch, stop_on_new_code
    from .paths import data_dir, repo_root
    server = uvicorn.Server(uvicorn.Config(create_app(), host=host, port=port, proxy_headers=False, log_level="info"))
    watch = CodeWatch(repo_root(), data_dir(), "lab-api")
    threading.Thread(target=stop_on_new_code, args=(server, watch), name="code-watch", daemon=True).start()
    server.run()
    return 0
