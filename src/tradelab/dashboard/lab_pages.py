"""The panel's Research and Trader pages: live Lab state, not analyzer tables, so they work in fixture mode too.

Research: control/research.yaml (every write commits only that file), data/research/status.json from the
research worker, and the backfill grid. Meditation (the top bar's button) is a 2-hour research pause in that file.
Trader: data/lab/traders.json written by lab-sync, plus buttons that call the Trader through the Lab.
"""
from __future__ import annotations

import os
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

from fastapi import Body, FastAPI, Form, Request
from fastapi.responses import HTMLResponse, JSONResponse, PlainTextResponse, Response

from ..research import config as rc
from ..research.backfill import Backfill, load_engine
from ..research.schedule import DAYS, base_state, override_active, override_end, state, window_on
from ..research.worker import read_status
from ..sync.client import TraderError, TraderUnreachable
from ..sync.lab import Lab, SyncError

UTC = timezone.utc
WORKER_STALE_S = 120


def _now() -> datetime:
    return datetime.now(UTC)


# ---------------- research ----------------
def week_view(cfg: dict, now: datetime) -> list[dict]:
    """7 rows (Mon..Sun of this week, local) of ON segments from the schedule (without the override)."""
    tz = ZoneInfo(cfg["timezone"])
    local_now = now.astimezone(tz)
    monday = local_now.date() - timedelta(days=local_now.weekday())
    days = []
    for i in range(7):
        d = monday + timedelta(days=i)
        segs, cur = [], None
        for slot in range(96):
            t = (datetime.combine(d, datetime.min.time()) + timedelta(minutes=15 * slot)).replace(tzinfo=tz)
            on, source, label = base_state(cfg, t.astimezone(UTC))
            kind = ("once" if source == "once" else "on") if on else None
            if cur and cur["kind"] == kind and cur["title"] == label:
                cur["end"] = slot + 1
            else:
                cur = {"kind": kind, "start": slot, "end": slot + 1, "title": label}
                segs.append(cur)
        now_pct = None
        if d == local_now.date():
            now_pct = round((local_now.hour * 60 + local_now.minute) / 1440 * 100, 2)
        days.append({"name": DAYS[i].title(), "date": d.isoformat(), "today": d == local_now.date(), "now": now_pct,
                     "segs": [{"kind": s["kind"], "left": s["start"] / 96 * 100, "width": (s["end"] - s["start"]) / 96 * 100,
                               "title": s["title"]} for s in segs if s["kind"]]})
    return days


def meditation(cfg: dict, now: datetime | None = None) -> dict | None:
    """{until, left_s} while a meditation runs, else None."""
    now = now or _now()
    o = cfg.get("override")
    if not o or o.get("why") != "meditate" or not override_active(cfg, now):
        return None
    end = override_end(cfg, o)
    return {"until": end.isoformat(), "left_s": max(0, int((end - now).total_seconds()))}


def meditation_state(root: Path) -> dict | None:
    try:
        return meditation(rc.load(root))
    except (OSError, ValueError, KeyError):         # a broken research.yaml never breaks the status bar
        return None


def set_meditation(root: Path, on: bool) -> str | None:
    """Start a 2-hour meditation, or end the running one (research follows the schedule again)."""
    cfg = rc.load(root)
    if on:
        return _apply(root, rc.meditate, "meditate 2 h")
    if meditation(cfg) is None:
        return None
    return _apply(root, rc.clear_override, "end meditation")


def research_data(root: Path, data: Path, now: datetime | None = None) -> dict:
    now = now or _now()
    cfg = rc.load(root)
    st = state(cfg, now)
    tz = ZoneInfo(cfg["timezone"])
    worker = read_status(data)
    stale = worker is None or (now - datetime.fromisoformat(worker["updated_at"])).total_seconds() > WORKER_STALE_S
    bf = Backfill(root, data, None, load_engine()).grid(now)
    return {"config": cfg, "state": {**st.as_dict(cfg["timezone"]), "on": st.on}, "worker": worker, "worker_stale": stale,
            "backfill": bf, "meditation": meditation(cfg, now), "today": now.astimezone(tz).date().isoformat(),
            "tomorrow": (now.astimezone(tz).date() + timedelta(days=1)).isoformat()}


def research_ctx(root: Path, data: Path, message: str | None = None, error: bool = False) -> dict:
    now = _now()
    d = research_data(root, data, now)
    cfg = d["config"]
    return {"r": d, "cfg": cfg, "st": d["state"], "worker": d["worker"], "worker_stale": d["worker_stale"],
            "bf": d["backfill"], "week": week_view(cfg, now), "days": DAYS, "message": message, "error": error,
            "windows": [{**w, "on": window_on(cfg, w)} for w in cfg["windows"]],
            "once": [{**w, "on": window_on(cfg, w)} for w in cfg["once"]]}


def _apply(root: Path, change, message: str) -> str:
    cfg = change(rc.load(root))
    commit = rc.save(root, cfg, f"{message} (owner, web panel)")
    return f"Saved{' · commit ' + commit if commit else ''}."


# ---------------- trader ----------------
def trader_ctx(root: Path, data: Path, message: str | None = None, error: bool = False) -> dict:
    lab = Lab(root, data, os.environ)
    return {"t": lab.summary(), "message": message, "error": error, "has_backup": "backup" in lab.clients()}


def register(app: FastAPI, render, root: Path, data: Path) -> None:
    def research_page(request: Request, message=None, error=False, status_code=200):
        return render(request, "pages/research.html", status_code=status_code, **research_ctx(root, data, message, error))

    def trader_page(request: Request, message=None, error=False):
        return render(request, "pages/trader.html", **trader_ctx(root, data, message, error))

    def htmx_only(request: Request):
        if request.headers.get("hx-request") != "true":
            return PlainTextResponse("Use the panel's buttons or the JSON API.", status_code=403)
        return None

    def research_change(request: Request, change, message: str):
        if denied := htmx_only(request):
            return denied
        try:
            return research_page(request, _apply(root, change, message))
        except (rc.ConfigError, ValueError) as e:
            return research_page(request, str(e), error=True)

    # ---- research: HTMX ----
    @app.get("/p/research/status", response_class=HTMLResponse)
    def p_research_status(request: Request):
        return render(request, "partials/research_status.html", **research_ctx(root, data))

    @app.post("/p/research/override", response_class=HTMLResponse)
    def p_override(request: Request, state: str = Form(...), duration: str = Form(""), until: str = Form("")):
        def change(cfg):
            end = _now() + rc.parse_duration(duration) if duration else (rc.until_local(until, cfg["timezone"]) if until else None)
            return rc.set_override(cfg, state, end)
        return research_change(request, change, "pause by hand" if state == "off" else "start by hand")

    @app.post("/p/research/override/clear", response_class=HTMLResponse)
    def p_override_clear(request: Request):
        return research_change(request, rc.clear_override, "follow the schedule again")

    @app.post("/p/research/windows", response_class=HTMLResponse)
    async def p_add_window(request: Request):
        form = await request.form()
        days, date = form.getlist("days"), form.get("date", "")
        start, end, st = form.get("start", ""), form.get("end", ""), form.get("state") or None

        def change(cfg):
            if date:
                return rc.add_once(cfg, date, start, end, st)[0]
            if not days:
                raise rc.ConfigError("pick at least one day")
            return rc.add_window(cfg, days, start, end, st)[0]
        return research_change(request, change, f"add window {'on ' + date if date else ','.join(days)} {start}-{end}")

    @app.post("/p/research/windows/{wid}/delete", response_class=HTMLResponse)
    def p_delete_window(request: Request, wid: str):
        return research_change(request, lambda cfg: rc.remove_window(cfg, wid), f"remove window {wid}")

    @app.post("/p/research/default", response_class=HTMLResponse)
    def p_default(request: Request, value: str = Form(...)):
        return research_change(request, lambda cfg: rc.set_default(cfg, value), f"default {value}")

    @app.post("/p/research/backfill/priority", response_class=HTMLResponse)
    def p_priority(request: Request, row: str = Form(...)):
        if denied := htmx_only(request):
            return denied
        Backfill(root, data, None).prioritize(row)
        return research_page(request, f"{row} goes next.")

    # ---- research: JSON ----
    def api_change(change, message: str):
        try:
            _apply(root, change, message)
        except (rc.ConfigError, ValueError) as e:
            return JSONResponse({"detail": str(e)}, status_code=422)
        return research_data(root, data)

    @app.get("/api/research")
    def api_research():
        return research_data(root, data)

    @app.post("/api/research/override")
    def api_override(body: dict = Body(...)):
        def change(cfg):
            until = body.get("until")
            end = rc.until_local(until, cfg["timezone"]) if until else None
            return rc.set_override(cfg, body.get("state", ""), end)
        return api_change(change, "override (API)")

    @app.delete("/api/research/override")
    def api_override_clear():
        return api_change(rc.clear_override, "follow the schedule again (API)")

    @app.post("/api/research/windows")
    def api_add_window(body: dict = Body(...)):
        def change(cfg):
            if body.get("date"):
                return rc.add_once(cfg, body["date"], body.get("start", ""), body.get("end", ""), body.get("state"))[0]
            return rc.add_window(cfg, body.get("days") or [], body.get("start", ""), body.get("end", ""), body.get("state"))[0]
        return api_change(change, "add window (API)")

    @app.delete("/api/research/windows/{wid}")
    def api_delete_window(wid: str):
        return api_change(lambda cfg: rc.remove_window(cfg, wid), f"remove window {wid} (API)")

    @app.put("/api/research/default")
    def api_default(body: dict = Body(...)):
        return api_change(lambda cfg: rc.set_default(cfg, body.get("default", "")), "default (API)")

    @app.post("/api/research/meditate")
    def api_meditate():
        return api_change(rc.meditate, "meditate 2 h (API)")

    @app.delete("/api/research/meditate")
    def api_meditate_end():
        if meditation_state(root) is None:
            return research_data(root, data)
        return api_change(rc.clear_override, "end meditation (API)")

    @app.get("/api/research/backfill")
    def api_backfill():
        return Backfill(root, data, None, load_engine()).grid()

    @app.post("/api/research/backfill/priority")
    def api_priority(body: dict = Body(...)):
        row = body.get("row") or f"{body.get('strategy')}@v{body.get('version')}"
        Backfill(root, data, None).prioritize(row)
        return Backfill(root, data, None, load_engine()).grid()

    # ---- trader ----
    def trader_action(action: str) -> str:
        lab = Lab(root, data, os.environ)
        if action == "check":
            for role in lab.clients():
                lab.check(role)
            return "Checked."
        if action == "pull":
            r = lab.pull("primary")
            return f"Collected {r['new_rows']} new rows; the Trader deleted {r.get('deleted_on_trader') or 0}."
        if action == "push":
            r = lab.push(force=False)
            return "Settings sent." if r["sent"] else "The Trader already has these settings."
        if action == "takeover":
            return " · ".join(lab.takeover())
        if action == "handback":
            return " · ".join(lab.handback())
        raise ValueError(action)

    @app.get("/api/trader")
    def api_trader():
        return Lab(root, data, os.environ).summary()

    @app.post("/api/trader/{action}")
    def api_trader_action(action: str):
        if action not in ("check", "pull", "push", "takeover", "handback"):
            return Response(status_code=404)
        try:
            msg = trader_action(action)
        except (TraderUnreachable, TraderError, SyncError) as e:
            return JSONResponse({"detail": str(e)}, status_code=502)
        return {"message": msg, **Lab(root, data, os.environ).summary()}

    @app.post("/p/trader/{action}", response_class=HTMLResponse)
    def p_trader_action(request: Request, action: str):
        if denied := htmx_only(request):
            return denied
        if action not in ("check", "pull", "push", "takeover", "handback"):
            return Response(status_code=404)
        try:
            return trader_page(request, trader_action(action))
        except (TraderUnreachable, TraderError, SyncError) as e:
            return trader_page(request, str(e), error=True)
