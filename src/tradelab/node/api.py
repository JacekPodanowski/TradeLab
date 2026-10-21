"""The Trader's HTTP API. The Trader never calls the Lab; it only answers.

Every endpoint except /healthz needs `Authorization: Bearer $TRADER_TOKEN`.

GET  /status                      alive, mode, broker, account, positions, bundle, journal, disk
GET  /export?after=<seq>          journal rows after seq, gzipped JSON lines (max 10,000 per page)
POST /ack {store_id, upto, count, sha256}   the Lab stored rows up to `upto`; matching -> delete them
PUT  /bundle                      trading settings from the Lab; applied at the next bar close
GET  /bundle                      applied + pending bundle
POST /standby, POST /resume       stop opening trades / start again ({"reason": "..."} optional)
GET  /bars?symbol&tf&start&end    closed bars from the broker (the Lab's backfill can use these)
GET  /quotes, POST /quotes {"on": bool}   live prices for the spread logger; off by default, switched without a restart
"""
from __future__ import annotations

import asyncio
import gzip
import hmac
import json
import logging
from contextlib import asynccontextmanager
from datetime import datetime, timedelta, timezone

from fastapi import Body, FastAPI, Query, Request
from fastapi.responses import JSONResponse, PlainTextResponse, Response

from ..broker.base import TIMEFRAMES, BrokerError, SymbolUnavailable
from .bundle import BundleStore, validate
from .runtime import TraderRuntime
from .settings import TraderSettings
from .store import AckMismatch, TraderStore

log = logging.getLogger("tradelab.trader")
UTC = timezone.utc
PAGE = 10_000
MAX_BAR_SPAN = {"M1": 31, "M5": 93, "M15": 186, "M30": 366, "H1": 732, "H4": 3660, "D1": 7320}   # days per request


def build(settings: TraderSettings, broker_factory=None, run_loop: bool = True):
    """(app, runtime, store) - split out so tests can drive the runtime directly."""
    if reason := settings.problem():
        raise SystemExit(f"tradelab trader: refusing to start. {reason}")
    store = TraderStore(settings.data / "trader.db", keep_days=settings.keep_days)
    bundles = BundleStore(settings.data)
    runtime = TraderRuntime(settings, store, bundles, broker_factory)

    @asynccontextmanager
    async def lifespan(_app):
        task = asyncio.create_task(runtime.run()) if run_loop else None
        yield
        if task:
            runtime.stop()
            try:
                await asyncio.wait_for(task, 10)
            except asyncio.TimeoutError:
                task.cancel()

    app = FastAPI(title="TradeLab Trader", docs_url=None, redoc_url=None, openapi_url=None, lifespan=lifespan)
    app.state.runtime, app.state.store = runtime, store
    expected = f"Bearer {settings.token}".encode()

    @app.middleware("http")
    async def auth(request: Request, call_next):
        if request.url.path == "/healthz":
            return await call_next(request)
        got = request.headers.get("authorization", "").encode()
        if not hmac.compare_digest(got, expected):
            return JSONResponse({"detail": "missing or wrong TRADER_TOKEN"}, status_code=401)
        return await call_next(request)

    @app.get("/healthz", response_class=PlainTextResponse)
    def healthz():
        return "ok"

    @app.get("/status")
    def status():
        return runtime.status()

    @app.get("/export")
    def export(after: int = Query(0, ge=0), limit: int = Query(PAGE, ge=1, le=PAGE)):
        rows = store.rows(after=after, limit=limit + 1)
        more = len(rows) > limit
        rows = rows[:limit]
        body = "".join(json.dumps(r, sort_keys=True, separators=(",", ":")) + "\n" for r in rows)
        return Response(gzip.compress(body.encode()), media_type="application/x-ndjson",
                        headers={"Content-Encoding": "gzip", "X-Store-Id": store.store_id,
                                 "X-Acked-Upto": str(store.acked_upto), "X-Count": str(len(rows)),
                                 "X-Last-Seq": str(rows[-1]["seq"] if rows else after), "X-More": "1" if more else "0"})

    @app.post("/ack")
    def ack(body: dict = Body(...)):
        if body.get("store_id") != store.store_id:
            return JSONResponse({"detail": f"store_id {body.get('store_id')!r} is not this database ({store.store_id})"},
                                status_code=409)
        try:
            return store.ack(int(body["upto"]), int(body["count"]), str(body["sha256"]))
        except (KeyError, ValueError, TypeError) as e:
            if isinstance(e, AckMismatch):
                return JSONResponse({"detail": str(e)}, status_code=409)
            return JSONResponse({"detail": f"bad acknowledgement: {e}"}, status_code=422)

    @app.put("/bundle")
    def put_bundle(bundle: dict = Body(...)):
        if errors := validate(bundle):
            store.add("event", {"code": "BUNDLE_REFUSED", "errors": errors[:20], "sha256": bundle.get("sha256")})
            return JSONResponse({"accepted": False, "errors": errors}, status_code=422)
        current = runtime.bundles.current()
        if current and current["sha256"] == bundle["sha256"]:
            return {"accepted": True, "sha256": bundle["sha256"], "note": "already applied"}
        runtime.bundles.set_pending(bundle)
        store.add("event", {"code": "BUNDLE_RECEIVED", "sha256": bundle["sha256"]})
        nxt = (datetime.now(UTC) + timedelta(minutes=1)).replace(second=0, microsecond=0)
        return {"accepted": True, "sha256": bundle["sha256"], "applies_at": nxt.isoformat()}

    @app.get("/bundle")
    def get_bundle():
        pending = runtime.bundles.pending()
        return {"applied": runtime.bundles.current(), "pending": pending["sha256"] if pending else None}

    @app.post("/standby")
    def standby(body: dict | None = Body(None)):
        changed = runtime.set_mode("standby", (body or {}).get("reason") or "requested by the Lab")
        return {"mode": runtime.mode, "changed": changed}

    @app.post("/resume")
    def resume(body: dict | None = Body(None)):
        changed = runtime.set_mode("trading", (body or {}).get("reason") or "requested by the Lab")
        return {"mode": runtime.mode, "changed": changed}

    @app.get("/bars")
    async def bars(symbol: str, tf: str, start: datetime, end: datetime):
        if tf not in TIMEFRAMES:
            return JSONResponse({"detail": f"tf must be one of {TIMEFRAMES}"}, status_code=422)
        start, end = (t if t.tzinfo else t.replace(tzinfo=UTC) for t in (start, end))
        if end <= start or (end - start).days > MAX_BAR_SPAN[tf]:
            return JSONResponse({"detail": f"range must be positive and at most {MAX_BAR_SPAN[tf]} days for {tf}"},
                                status_code=422)
        try:
            got = await runtime.bars(symbol, tf, start, end)
        except SymbolUnavailable as e:
            return JSONResponse({"detail": str(e), "code": e.code}, status_code=404)
        except BrokerError as e:
            return JSONResponse({"detail": str(e), "code": e.code}, status_code=503)
        return [[int(b.time.timestamp()), b.open, b.high, b.low, b.close, b.volume] for b in got]

    @app.get("/quotes")
    async def quotes():
        """Live bid / ask of every symbol both brokers offer (the spread logger); `on: false` when switched off."""
        return runtime.quotes.snapshot()

    @app.post("/quotes")
    async def quotes_switch(body: dict = Body(...)):
        if not isinstance(body.get("on"), bool):
            return JSONResponse({"detail": "send {\"on\": true} or {\"on\": false}"}, status_code=422)
        changed = await runtime.quotes.set(body["on"])
        return {"on": runtime.quotes.on, "changed": changed}

    @app.get("/symbols")
    async def symbols():
        """The broker's symbol names (read-only): the Lab maps a new symbol from them (config/brokers/<name>.yaml)
        through the Trader, which holds the one login (docs/BROKER.md -> Who logs in)."""
        try:
            return await runtime.broker_symbols()
        except BrokerError as e:
            return JSONResponse({"detail": str(e), "code": e.code}, status_code=503)

    @app.get("/deals")
    async def deals(position_id: str = Query(..., min_length=1, max_length=40)):
        """A position's deals at the broker, read-only (the Lab's `trader repair-trades`, I-014)."""
        try:
            got = await runtime.deals_for(position_id)
        except BrokerError as e:
            return JSONResponse({"detail": str(e), "code": e.code}, status_code=503)
        return [{**d.__dict__, "time": d.time.astimezone(UTC).isoformat()} for d in got]

    return app, runtime, store


def create_app():
    """uvicorn factory: `tradelab trader serve`."""
    return build(TraderSettings.from_env())[0]
