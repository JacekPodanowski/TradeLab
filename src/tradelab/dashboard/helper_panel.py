"""The PC helper on the Research page (research/helper.py; docs/CORES.md -> The PC helper): its state and the Full
power button. Read and written here, on the PC (data/helper/), never through the lab-api: the helper and its Full
power belong to this machine."""
from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path

from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse, PlainTextResponse

from ..research import helper

UTC = timezone.utc
STALE_S = 60                   # a state older than this: the helper isn't running


def ctx(data: Path, now: datetime | None = None) -> dict:
    now = now or datetime.now(UTC)
    st = helper.read_state(data)
    age = None
    if st:
        try:
            age = (now - datetime.fromisoformat(st["at"])).total_seconds()
        except (KeyError, TypeError, ValueError):
            age = None
    until = helper.full_until(data, now)
    return {"hp": st, "hp_on": age is not None and age <= STALE_S, "hp_full": until.isoformat(timespec="minutes") if until else None,
            "hp_hours": (1, 3, 6, 12)}


def register(app: FastAPI, render, data: Path) -> None:
    def card(request: Request):
        return render(request, "partials/helper_card.html", **ctx(data))

    @app.get("/p/helper", response_class=HTMLResponse)
    def p_helper(request: Request):
        return card(request)

    @app.post("/p/helper/full", response_class=HTMLResponse)
    def p_helper_full(request: Request, hours: float = Form(0)):
        """Full power for 1-12 h (0 = off): all the helper's cores, the back-off ignored."""
        if request.headers.get("hx-request") != "true":
            return PlainTextResponse("Use the panel's buttons or `tradelab research full`.", status_code=403)
        helper.set_full(data, hours or None)
        return card(request)
