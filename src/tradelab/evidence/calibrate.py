"""The calibrator: tiers 1 and 2 tune themselves from what happened on the demo (docs/EVIDENCE.md §6, T-19).

    step(root, data, stop=None, now=None) -> str | None     at most once every `calibrate.every_days`; None = not due
    due(root, data, now=None) -> bool                        whether step would run now (the worker asks first)

Tier 2 (a gate's `alpha` / `q` / `conf` marked auto): the realised false-discovery rate = the share of forward
outcomes that were bad (a version tier 2 sent to the demo, then retired or clearly worse than its champion).
With at least `min_outcomes` since the value's last move and at most one move per `min_days_between_moves`:
the rate's upper `bound_conf` bound below `target_fdr` → loosen one step (research is slower than it needs to
be); its lower bound above the target → tighten one step; otherwise hold.

Tier 1 (screen.evolver's `eta`): the yield = the share of screened-in candidates that became findings. Below
`screen_yield.low` → tighten (keep fewer: the screen wastes backtests on noise); above `high` → loosen (keep
more: it probably drops good ones).

Only values with `auto: true`, only inside the owner's [min, max], never the commit tier (config refuses it), never
the holdout (the forward outcomes are new data). Moves go to data/evidence/tuned.json and events.jsonl.
"""
from __future__ import annotations

import json
from datetime import datetime, timedelta, timezone
from pathlib import Path

from .config import Param
from .gates import config
from .ledger import Ledger
from .stats import clopper_pearson

UTC = timezone.utc
LOOSER_WHEN_HIGHER = {"alpha", "q", "max_p"}          # more discoveries allowed
LOOSER_WHEN_LOWER = {"conf", "n", "min_effect_r", "eta", "min"}   # a lower bar (eta: keep more candidates)


def _load(p: Path, default):
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return default


def _save(p: Path, obj) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(".tmp")
    tmp.write_text(json.dumps(obj, indent=1, sort_keys=True), encoding="utf-8")
    tmp.replace(p)


def _since(rows: list[dict], at: str | None) -> list[dict]:
    return [r for r in rows if not at or (r.get("at") or "") > at]


def _move(p: Param, loosen: bool) -> float | None:
    """The value one step looser / stricter, inside the bounds; None when already at the bound."""
    name = p.key.rsplit(".", 1)[-1]
    up = (name in LOOSER_WHEN_HIGHER) == loosen
    new = round(float(p.value) + (p.step if up else -p.step), 6)
    if p.min is not None and new < p.min - 1e-12 or p.max is not None and new > p.max + 1e-12:
        return None
    return new


def plan(root: Path, data: Path, now: datetime) -> list[dict]:
    """The moves the calibrator would make now: [{key, from, to, why}], and the holds with their reason."""
    cfg = config(root, data)
    cal = cfg.calibrate or {}
    led = Ledger(data)
    tuned = cfg.tuned
    out = []
    forwards = led.forwards()
    decisions = led.rows("decision")
    for p in cfg.params():
        if not p.auto or p.step is None:
            continue
        name = p.key.rsplit(".", 1)[-1]
        if name not in LOOSER_WHEN_HIGHER | LOOSER_WHEN_LOWER:
            continue
        last = (tuned.get(p.key) or {}).get("at")
        if last and datetime.fromisoformat(last) > now - timedelta(days=int(cal.get("min_days_between_moves", 30))):
            out.append({"key": p.key, "hold": f"moved {last[:10]}: at most one step per "
                                              f"{int(cal.get('min_days_between_moves', 30))} days"})
            continue
        if p.key.startswith(("decide.", "defaults.decide.")):
            fw = _since(forwards, last)
            bad = sum(1 for f in fw if f.get("outcome") == "bad")
            n = len(fw)
            need = int(cal.get("min_outcomes", 10))
            if n < need:
                out.append({"key": p.key, "hold": f"{n} forward outcomes since the last move (needs {need})"})
                continue
            lo, hi = clopper_pearson(bad, n, float(cal.get("bound_conf", 0.90)))
            target = float(cal.get("target_fdr", 0.20))
            rate = f"{bad}/{n} bad ({bad / n:.0%}, {float(cal.get('bound_conf', 0.90)):.0%} bounds {lo:.2f}-{hi:.2f})"
            if hi < target:
                new, why = _move(p, loosen=True), f"loosen: {rate} < target {target:.2f}"
            elif lo > target:
                new, why = _move(p, loosen=False), f"tighten: {rate} > target {target:.2f}"
            else:
                out.append({"key": p.key, "hold": f"{rate}: around the target {target:.2f}"})
                continue
        elif p.key.startswith("screen.evolver"):
            y = cal.get("screen_yield") or {}
            scr = [d for d in _since(decisions, last) if d.get("gate") == "screen.evolver" and d.get("result") == "pass"]
            found = {d.get("subject") for d in decisions if d.get("gate") == "decide.evolver_finding"
                     and d.get("result") == "pass"}
            need = int(y.get("min_screened", 20))
            if len(scr) < need:
                out.append({"key": p.key, "hold": f"{len(scr)} screened-in candidates since the last move (needs {need})"})
                continue
            yld = sum(1 for d in scr if d.get("subject") in found) / len(scr)
            if yld < float(y.get("low", 0.10)):
                new, why = _move(p, loosen=False), f"tighten: yield {yld:.0%} < {float(y.get('low', 0.10)):.0%}"
            elif yld > float(y.get("high", 0.50)):
                new, why = _move(p, loosen=True), f"loosen: yield {yld:.0%} > {float(y.get('high', 0.50)):.0%}"
            else:
                out.append({"key": p.key, "hold": f"yield {yld:.0%}: inside the band"})
                continue
        else:
            continue
        if new is None:
            out.append({"key": p.key, "hold": f"{why}, but {p.value} is at the owner's bound"})
        else:
            out.append({"key": p.key, "from": p.value, "to": new, "why": why})
    return out


def due(root: Path, data: Path, now: datetime | None = None) -> bool:
    """Enabled, and the last run is at least `every_days` old (or there was none)."""
    now = (now or datetime.now(UTC)).astimezone(UTC)
    cal = config(Path(root), Path(data)).calibrate or {}
    if not cal.get("enabled", True):
        return False
    last = _load(Path(data) / "evidence" / "calibrate.json", {}).get("last_run")
    return not last or datetime.fromisoformat(last) <= now - timedelta(days=int(cal.get("every_days", 7)))


def step(root: Path, data: Path, stop=None, now: datetime | None = None) -> str | None:
    root, data = Path(root), Path(data)
    now = (now or datetime.now(UTC)).astimezone(UTC)
    if (stop is not None and stop.is_set()) or not due(root, data, now):
        return None
    st_p = data / "evidence" / "calibrate.json"
    st = _load(st_p, {})
    moves = plan(root, data, now)
    at = now.isoformat(timespec="seconds")
    done = [m for m in moves if "to" in m]
    if done:
        tuned = _load(data / "evidence" / "tuned.json", {})
        ev_p = data / "evidence" / "events.jsonl"
        ev_p.parent.mkdir(parents=True, exist_ok=True)
        with ev_p.open("a", encoding="utf-8") as f:
            for m in done:
                tuned[m["key"]] = {"value": m["to"], "at": at, "from": m["from"], "why": m["why"]}
                f.write(json.dumps({"at": at, "event": "TUNE", **m}) + "\n")
        _save(data / "evidence" / "tuned.json", tuned)
    st.update(last_run=at, last=moves)
    _save(st_p, st)
    if done:
        return "calibrator: " + "; ".join(f"{m['key']} {m['from']}→{m['to']} ({m['why']})" for m in done)
    return f"calibrator: nothing to move ({len(moves)} values held)"
