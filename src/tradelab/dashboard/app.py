"""TradeLab web panel: pages (Jinja2 + HTMX partials), the JSON API (/api), the auth switch and fixture mode.

Run locally with sample data:
    DASHBOARD_FIXTURES=1 uvicorn tradelab.dashboard.app:app --port 7777
"""
import hashlib
import os
from contextlib import asynccontextmanager
from datetime import date
from pathlib import Path
from typing import Literal
from urllib.parse import quote, urlsplit

from fastapi import FastAPI, Form, Query, Request
from fastapi.responses import HTMLResponse, JSONResponse, PlainTextResponse, RedirectResponse, Response
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from ..research import helper
from . import helper_panel, lab_pages
from .api import AnalyzerSource, DataUnavailable, FixtureSource, NotFound
from .auth import COOKIE, Auth
from .remote import LabClient, RemoteSource
from .render import make_templates
from .settings import Settings

# Request handlers import these lazily (see api.py, lab_pages.py). A first import inside two request threads at once
# deadlocks (_frozen_importlib._DeadlockError, analyzer.stats, 2026-11-01), so they are all imported here, before any thread.
from ..analyzer import flags as _flags, load as _load, stats as _stats  # noqa: F401
from ..broker import profiles as _profiles  # noqa: F401
from ..formations import run as _f_run, spec as _f_spec, widen as _f_widen  # noqa: F401
from ..research import book as _book, gate as _gate, harvester as _harvester  # noqa: F401
from .. import gitsync as _gitsync  # noqa: F401

PAGES = [("overview", "Overview"), ("strategies", "Strategies"), ("formations", "Formations"), ("trades", "Trades"), ("trader", "Trader"),
         ("research", "Research"), ("harvester", "WebHarvester"), ("agent", "Agent"), ("health", "Health"), ("review", "Review")]
PAGE_IDS = {p for p, _ in PAGES}
NAV = [p for p in PAGES if p[0] != "review"]   # owner, 2026-10-11: Review left the nav for room; #review still opens
PUBLIC = ("/login", "/static/", "/healthz")
TRADES_PAGE_LIMIT = 50
HEARTBEAT_OK_S = 180          # the Trader's heartbeat as lab-sync (every minute) last saw it; older = ERROR


class Decision(BaseModel):
    decision: Literal["keep", "pin", "prune"]


def _safe_next(url: str | None) -> str:
    return url if url and url.startswith("/") and not url.startswith("//") else "/"


def create_app(settings: Settings | None = None, source=None, lab_client: LabClient | None = None) -> FastAPI:
    settings = settings or Settings.from_env()
    client = lab_client or (LabClient(settings.lab_url, settings.lab_token) if settings.lab_url and not settings.fixtures else None)
    source = source or (FixtureSource() if settings.fixtures else RemoteSource(client) if client else AnalyzerSource(settings.repo_root))
    auth = Auth(settings.auth_file) if settings.auth == "login" else None
    templates = make_templates()

    @asynccontextmanager
    async def lifespan(_app):
        if settings.published_host and (reason := settings.unsafe_reason()):
            raise RuntimeError(reason)          # refuse to start: no login on a published address
        yield

    app = FastAPI(title="TradeLab", docs_url=None, redoc_url=None, openapi_url=None, lifespan=lifespan)
    app.state.settings, app.state.source, app.state.auth = settings, source, auth
    app.mount("/static", StaticFiles(directory=Path(__file__).parent / "static"), name="static")

    # ---------------- guard: localhost safety net, cross-site POSTs, login ----------------
    @app.middleware("http")
    async def guard(request: Request, call_next):
        server = request.scope.get("server") or (None, None)
        if reason := settings.unsafe_reason(server[0]):
            return PlainTextResponse("Refusing to serve: " + reason, status_code=403)
        path = request.url.path
        if request.method in ("POST", "PUT", "DELETE", "PATCH"):
            origin = request.headers.get("origin")
            if origin and origin != "null" and urlsplit(origin).netloc != request.headers.get("host"):
                return PlainTextResponse("Cross-site request refused.", status_code=403)
        request.state.user = None
        if auth and not path.startswith(PUBLIC):
            request.state.user = auth.user(request.cookies.get(COOKIE))
            if not request.state.user:
                if path.startswith("/api/"):
                    return JSONResponse({"detail": "login required"}, status_code=401)
                if path.startswith("/p/"):
                    return Response(status_code=401, headers={"HX-Redirect": "/login"})
                return RedirectResponse("/login" + (f"?next={quote(path)}" if path != "/" else ""), status_code=303)
        return await call_next(request)

    def render(request: Request, name: str, status_code: int = 200, **ctx) -> HTMLResponse:
        ctx.update(sample=source.sample, auth_on=auth is not None, user=getattr(request.state, "user", None),
                   now=source.now(), pages=NAV, broker=os.environ.get("BROKER", "").upper(),
                   remote=client is not None)
        return templates.TemplateResponse(request, name, ctx, status_code=status_code)

    data = settings.repo_root / "data"
    call = client.call if client else lab_pages.local_call(settings.repo_root, data)    # on the VPS, or here
    def work(ctx: dict) -> dict:
        """Both machines' work (T-102): the VPS's cores from its status, this PC's from data/helper/."""
        return {"work": helper_panel.work_line(data, ctx.get("worker"), (ctx.get("st") or {}).get("on")),
                **helper_panel.ctx(data, ctx.get("worker"))}   # the helper card rendered in place: a live morph keeps it

    lab_pages.register(app, render, settings.repo_root, data, call, local=work)
    helper_panel.register(app, render, data, call)             # the PC helper: Sleep / Full power are written here (the VPS)

    def safe(fn, *a, **k):
        try:
            return fn(*a, **k)
        except DataUnavailable:
            return None

    def status_ctx() -> dict:
        st = safe(source.status) or {"state": "stopped", "mode": None, "heartbeat_age_s": None, "components": [], "review_open": None}
        age = st.get("heartbeat_age_s")
        cores = safe(call, "cores_ctx") or {}
        return {"st": st, "hb_ok": age is not None and age <= HEARTBEAT_OK_S, "med": helper_panel.med_state(data),
                "work": helper_panel.work_line(data, cores.get("worker"), (cores.get("st") or {}).get("on"))
                if cores else None}

    # ---------------- shell + pages ----------------
    @app.get("/", response_class=HTMLResponse)
    def index(request: Request):
        return render(request, "base.html", **status_ctx())

    @app.get("/healthz", response_class=PlainTextResponse)
    def healthz():
        return "ok"

    def page_ctx(page: str) -> dict:
        if page == "overview":
            ag = source.agent()
            return {"ov": source.overview(), "board": source.leaderboard(), "last_night": ag.get("last_night"),
                    "evolution": ag["evolution"], "note": ag.get("note"), "review": ag.get("review"), "reviews": ag.get("reviews") or [],
                    "flags": source.flags(), "positions": source.positions()}
        if page == "strategies":
            from .api import strategy_rows
            bt = source.backtests()
            traded = source.traded_versions(bt) if hasattr(source, "traded_versions") else None
            from ..research.gate import read as read_gate
            return {"rows": strategy_rows(source.families(), source.leaderboard(), bt, source.trading(), traded,
                                          read_gate(settings.repo_root)),
                    "periods": ["1Y", "3Y", "5Y", "10Y"], "book": safe(call, "book_card")}
        if page == "trades":
            return {"options": source.trade_options(), "trades": source.trades(limit=TRADES_PAGE_LIMIT),
                    "limit": TRADES_PAGE_LIMIT, "f": {}}
        if page == "agent":
            return {"ag": source.agent()}
        if page == "health":
            return {"h": source.health()}
        if page == "research":
            return lab_pages.merge_local(call("research_ctx"), work)
        if page == "formations":
            return call("formations_ctx")
        if page == "trader":
            return call("trader_ctx")
        if page == "harvester":
            return call("harvester_ctx")
        return {"items": source.review()}

    @app.get("/p/status", response_class=HTMLResponse)
    def p_status(request: Request):
        return render(request, "partials/status.html", **status_ctx())

    @app.post("/p/meditate", response_class=HTMLResponse)
    def p_meditate(request: Request, on: bool = Form(...)):
        """The top bar's zzz (owner, 2026-10-11; T-102): the PC helper sleeps 2 h (its tasks go back to the VPS,
        its workers exit), or wakes; the VPS keeps researching (its own pause: the Research page)."""
        if request.headers.get("hx-request") != "true":
            return PlainTextResponse("Use the panel's button or POST/DELETE /api/helper/sleep.", status_code=403)
        helper.set_sleep(data, helper_panel.MEDITATE_H, on=on, why="meditate")
        return render(request, "partials/status.html", **status_ctx())

    @app.get("/p/overview/{part}", response_class=HTMLResponse)
    def p_overview_part(request: Request, part: Literal["tiles", "flags", "positions"]):
        try:
            data = {"tiles": lambda: {"ov": source.overview()}, "flags": lambda: {"flags": source.flags()},
                    "positions": lambda: {"positions": source.positions(), "ov": source.overview()}}[part]()
        except DataUnavailable:
            return Response(status_code=503)
        return render(request, f"partials/{part}.html", **data)

    @app.get("/p/trades/rows", response_class=HTMLResponse)
    def p_trade_rows(request: Request, variant: str = "", symbol: str = "", tf: str = "", side: str = "",
                     exit: str = "", date_from: str = Query("", alias="from"), date_to: str = Query("", alias="to")):
        f = dict(variant=variant or None, symbol=symbol or None, tf=tf or None, side=side or None, exit=exit or None,
                 date_from=_date(date_from), date_to=_date(date_to))
        try:
            rows = source.trades(limit=TRADES_PAGE_LIMIT, **f)
        except DataUnavailable:
            return Response(status_code=503)
        return render(request, "partials/trade_rows.html", trades=rows, limit=TRADES_PAGE_LIMIT)

    @app.get("/p/trades/{trade_id}", response_class=HTMLResponse)
    def p_trade(request: Request, trade_id: str):
        try:
            t = source.trade(trade_id)
        except NotFound:
            return Response(status_code=404)
        except DataUnavailable:
            return Response(status_code=503)
        return render(request, "partials/trade_detail.html", t=t)

    @app.post("/p/review/{item_id}", response_class=HTMLResponse)
    def p_review(request: Request, item_id: str, decision: Literal["keep", "pin", "prune"] = Form()):
        if request.headers.get("hx-request") != "true":
            return PlainTextResponse("Use the panel's buttons or POST /api/review/{id}.", status_code=403)
        try:
            result = source.decide(item_id, decision)
        except NotFound:
            return Response(status_code=404)
        except DataUnavailable:
            return Response(status_code=503)
        item = next(it for it in source.review() if it["id"] == item_id)
        return render(request, "partials/review_item.html", it=item, message=result["message"],
                      review_open=source.status()["review_open"])

    @app.get("/p/{page}", response_class=HTMLResponse)
    def p_page(request: Request, page: str):
        if page not in PAGE_IDS:
            return Response(status_code=404)
        try:
            ctx = page_ctx(page)
        except DataUnavailable as e:
            return live(request, render(request, "partials/unavailable.html", page=page, title=dict(PAGES)[page], message=str(e)))
        return live(request, render(request, f"pages/{page}.html", **ctx))

    def live(request: Request, resp: HTMLResponse) -> Response:
        """The open page refreshes itself (static/app.js, owner 2026-10-06): every page carries the hash of its HTML
        (X-Live-Hash); a refresh that sends the hash of what it shows gets 204 while nothing changed."""
        h = hashlib.sha1(resp.body).hexdigest()[:16]
        if request.headers.get("x-live-hash") == h:
            return Response(status_code=204, headers={"X-Live-Hash": h})
        resp.headers["X-Live-Hash"] = h
        return resp

    # ---------------- JSON API (docs/FRONTEND.md §6) ----------------
    @app.exception_handler(DataUnavailable)
    async def unavailable(_request, exc):
        return JSONResponse({"detail": str(exc)}, status_code=503)

    @app.exception_handler(NotFound)
    async def not_found(_request, exc):
        return JSONResponse({"detail": f"not found: {exc}"}, status_code=404)

    @app.get("/api/status")
    def api_status():
        return source.status()

    @app.get("/api/overview")
    def api_overview():
        return source.overview()

    @app.get("/api/equity")
    def api_equity(range: Literal["30", "60", "all"] = "60"):
        return source.equity(range)

    @app.get("/api/daily")
    def api_daily(days: int = Query(30, ge=1, le=366)):
        return source.daily(days)

    @app.get("/api/leaderboard")
    def api_leaderboard():
        return source.leaderboard()

    @app.get("/api/fit")
    def api_fit():
        return source.fit()

    @app.get("/api/flags")
    def api_flags():
        return source.flags()

    @app.get("/api/positions")
    def api_positions():
        return source.positions()

    @app.get("/api/families")
    def api_families():
        return source.families()

    @app.get("/api/trades")
    def api_trades(variant: str | None = None, symbol: str | None = None, tf: str | None = None,
                   side: Literal["long", "short"] | None = None, exit: str | None = None,
                   date_from: date | None = Query(None, alias="from"), date_to: date | None = Query(None, alias="to"),
                   limit: int = Query(100, ge=1, le=1000)):
        return source.trades(variant=variant, symbol=symbol, tf=tf, side=side, exit=exit,
                             date_from=date_from, date_to=date_to, limit=limit)

    @app.get("/api/trades/{trade_id}")
    def api_trade(trade_id: str):
        return source.trade(trade_id)

    @app.get("/api/agent")
    def api_agent():
        return source.agent()

    @app.get("/api/health")
    def api_health():
        return source.health()

    @app.get("/api/review")
    def api_review():
        return source.review()

    @app.post("/api/review/{item_id}")
    def api_review_post(item_id: str, body: Decision):
        return source.decide(item_id, body.decision)

    # ---------------- login (DASHBOARD_AUTH=login) ----------------
    @app.get("/login", response_class=HTMLResponse)
    def login_page(request: Request, next: str = "/"):
        if not auth:
            return RedirectResponse("/", status_code=303)
        return render(request, "login.html", next=_safe_next(next), error=None, username="",
                      configured=auth.configured)

    @app.post("/login", response_class=HTMLResponse)
    def login(request: Request, username: str = Form(""), password: str = Form(""), remember: bool = Form(False),
              next: str = Form("/")):
        if not auth:
            return RedirectResponse("/", status_code=303)
        client = request.client.host if request.client else "?"
        ctx = dict(next=_safe_next(next), username=username, configured=auth.configured)
        if wait := auth.retry_after(client):
            mins = max(1, round(wait / 60))
            return render(request, "login.html", status_code=429, error=f"Too many attempts. Try again in {mins} min.", **ctx)
        if not auth.check(client, username, password):
            return render(request, "login.html", status_code=401, error="Wrong username or password", **ctx)
        value, ttl = auth.make_session(username, remember)
        resp = RedirectResponse(_safe_next(next), status_code=303)
        secure = settings.cookie_secure if settings.cookie_secure is not None else request.url.scheme == "https"
        resp.set_cookie(COOKIE, value, max_age=ttl if remember else None, httponly=True, samesite="strict",
                        secure=secure, path="/")
        return resp

    @app.post("/logout")
    def logout():
        resp = RedirectResponse("/login", status_code=303)
        resp.delete_cookie(COOKIE, path="/")
        return resp

    return app


def _date(s: str) -> date | None:
    try:
        return date.fromisoformat(s) if s else None
    except ValueError:
        return None


app = create_app()
