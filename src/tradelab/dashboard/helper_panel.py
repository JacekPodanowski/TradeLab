"""The PC helper on the panel (research/helper.py; docs/CORES.md -> The PC helper, docs/VPS.md -> The PC helps): its
state, Sleep / Wake, Full power, the top bar's meditation (zzz) and the one work line for both machines ("VPS 4/4 ·
PC 6/8 (backed off)"). The panel runs on the VPS (owner, 2026-10-17): Sleep and Full power are written in the VPS's
data/helper/ and reach the helper in its next sync (helper.apply_ctl); the helper's state is the VPS's view of it
(remote.Hub.status, `worker.helper`). With the panel on the same machine as the helper (a dev setup) data/helper/
state.json wins. The VPS's own pause is the Research page's "Pause VPS research" (control/research.yaml)."""
from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path

from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse, PlainTextResponse

from ..research import helper

UTC = timezone.utc
STALE_S = 60                   # a state older than this: the helper isn't running
MEDITATE_H = 2                 # the top bar's zzz: the PC helper sleeps this long
SLEEP_HOURS = (1, 2, 4, 6, 12)


def _fresh(st: dict | None, now: datetime) -> bool:
    try:
        return (now - datetime.fromisoformat(st["at"])).total_seconds() <= STALE_S
    except (KeyError, TypeError, ValueError):
        return False


def hub_view(h: dict | None, now: datetime) -> dict | None:
    """The VPS's view of a helper elsewhere (Hub.status) in the shape of data/helper/state.json, for the card."""
    if not h or not h.get("name"):
        return None
    return {"at": h.get("seen") or now.isoformat(timespec="seconds"), "name": h["name"], "mode": h.get("mode") or helper.MODES[0],
            "cores": int(h.get("cores") or 0), "most": int(h.get("most") or h.get("known_cores") or 0),
            "load": h.get("load"), "running": [None] * int(h.get("running") or 0), "link": {"ok": True},
            "updating": None if h.get("code_ok", True) else "updating to the VPS's code"}


def ctx(data: Path, worker: dict | None = None, now: datetime | None = None) -> dict:
    now = now or datetime.now(UTC)
    st = helper.read_state(data)
    until = helper.full_until(data, now)
    on = _fresh(st, now)
    if not on and (view := hub_view((worker or {}).get("helper"), now)) and (worker or {}).get("helper", {}).get("online"):
        st, on = view, True                                    # the helper runs on another machine: the VPS's view
    return {"hp": st, "hp_on": on, "hp_full": until.isoformat(timespec="minutes") if until else None,
            "hp_sleep": helper.sleep_state(data, now), "hp_hours": (1, 3, 6, 12), "hp_sleep_hours": SLEEP_HOURS,
            "hp_mode_text": helper.MODE_TEXT}


def med_state(data: Path, now: datetime | None = None) -> dict | None:
    """The top bar's zzz button: {until, left_s} while the PC helper sleeps (None while awake). A Sleep with no
    end shows as on, with no countdown."""
    now = now or datetime.now(UTC)
    sl = helper.sleep_state(data, now)
    if sl is None:
        return None
    if not sl.get("until"):
        return {"until": "open", "left_s": 0}
    end = datetime.fromisoformat(sl["until"])
    return {"until": sl["until"], "left_s": max(0, int((end - now).total_seconds()))}


def pc_part(data: Path, worker: dict | None = None, now: datetime | None = None) -> dict:
    """This PC's share of the work: {state, busy, cores, text}. state: off | one of helper.MODES |
    updating | unreachable. From data/helper/state.json while the helper runs here, else the VPS's view of it."""
    now = now or datetime.now(UTC)
    st = helper.read_state(data)
    sl = helper.sleep_state(data, now)
    if _fresh(st, now):
        busy, cores, mode = len(st.get("running") or []), int(st.get("most") or st.get("cores") or 0), st.get("mode")
        if sl or mode == "sleep":
            state, why = "sleep", "asleep" + (f" until {sl['until'][11:16]} UTC" if sl and sl.get("until") else "")
        elif not (st.get("link") or {}).get("ok", True):
            state, why = "unreachable", "can't reach the VPS"
        elif st.get("updating"):
            state, why = "updating", "updating to the VPS's code"
        elif mode == "backoff":
            state, why = "backoff", "back-off: " + (((st.get("load") or {}).get("why")) or "the PC is in use")
        else:
            state = mode or helper.MODES[0]
            why = helper.MODE_TEXT.get(state, state)
    else:
        h = (worker or {}).get("helper") or {}
        if h.get("online"):                                # the helper runs on another machine than this panel
            busy, cores, state = int(h.get("running") or 0), int(h.get("cores") or 0), h.get("mode") or helper.MODES[0]
            why = helper.MODE_TEXT.get(state, state)
        else:
            busy, cores, state = 0, int(h.get("known_cores") or 0), "off"
            why = "asleep, helper stopped" if sl else "off: the helper container isn't running"
    return {"state": state, "busy": busy, "cores": cores, "why": why,
            "text": f"PC {busy}/{cores}" if cores else f"PC ({why})"}       # owner, 2026-10-11: no reason; `why` is the tooltip


def vps_part(worker: dict | None, on: bool | None = None) -> dict:
    """The VPS's share: its own cores in use / its cores, and whether its research sleeps."""
    w = worker or {}
    local = int(w.get("cores_local") or 0)
    cores = [c for c in (w.get("cores") or []) if isinstance(c, dict)]
    busy = sum(1 for c in cores if c.get("now") and not c.get("pc"))
    total = local or sum(1 for c in cores if not c.get("pc"))
    asleep = on is False or (on is None and w.get("asleep"))
    return {"busy": busy, "cores": total, "asleep": bool(asleep),
            "text": f"VPS {busy}/{total}" + (" (asleep)" if asleep else "") if total else "VPS (not reporting)"}


def work_line(data: Path, worker: dict | None, on: bool | None = None, now: datetime | None = None) -> dict:
    """One work status for both machines (owner, 2026-10-11): {"vps", "pc", "text": "VPS 4/4 · PC 6/8 (...)"}."""
    v, p = vps_part(worker, on), pc_part(data, worker, now)
    return {"vps": v, "pc": p, "text": f"{v['text']} · {p['text']}"}


def register(app: FastAPI, render, data: Path, call=None) -> None:
    def card(request: Request):
        try:
            worker = ((call("cores_ctx") if call else None) or {}).get("worker")
        except Exception:                                      # noqa: BLE001  the card shows without the VPS's view
            worker = None
        return render(request, "partials/helper_card.html", **ctx(data, worker))

    def hx(request: Request):
        if request.headers.get("hx-request") != "true":
            return PlainTextResponse("Use the panel's buttons, `tradelab research sleep|full`, or /api/helper/sleep.",
                                     status_code=403)
        return None

    @app.get("/p/helper", response_class=HTMLResponse)
    def p_helper(request: Request):
        return card(request)

    @app.post("/p/helper/full", response_class=HTMLResponse)
    def p_helper_full(request: Request, hours: float = Form(0)):
        """Full power for 1-12 h (0 = off): all the helper's cores, the back-off ignored."""
        if denied := hx(request):
            return denied
        helper.set_full(data, hours or None)
        return card(request)

    @app.post("/p/helper/sleep", response_class=HTMLResponse)
    def p_helper_sleep(request: Request, hours: float = Form(0), on: str | None = Form(None)):
        """This PC's Sleep for `hours` (0: until woken), or Wake (on=false). The VPS keeps researching.
        `on` is read by hand: newer FastAPI reads a missing bool form field as False (an unchecked box), so the Sleep
        buttons, which send only `hours`, woke the PC instead."""
        if denied := hx(request):
            return denied
        helper.set_sleep(data, hours or None, on=(on or "true").strip().lower() not in ("false", "0", "off", "no"))
        return card(request)

    @app.get("/api/helper")
    def api_helper():
        return {"state": helper.read_state(data), "sleep": helper.sleep_state(data),
                "full_until": (u.isoformat() if (u := helper.full_until(data)) else None)}

    @app.post("/api/helper/sleep")
    def api_helper_sleep(hours: float | None = None):
        helper.set_sleep(data, hours, why="sleep")
        return api_helper()

    @app.delete("/api/helper/sleep")
    def api_helper_wake():
        helper.set_sleep(data, on=False)
        return api_helper()
