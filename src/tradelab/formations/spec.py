"""A formation file (formations/README.md) as the TSF documents the Formationer runs, and the one writer of its
verdict.

    detect_doc(f)   the formation as a throw-away TSF strategy: entry = detect (tests/unit/test_formations.py
                    compiles every file the same way), so detection is the strategy engine's own code
    trade_doc(f)    the mini-backtest: the claim as a trade, a 1-ATR stop, a target at the claim's move_atr,
                    closed at the claim's horizon; the detected side, or its opposite for `direction: against`
    write_verdict() rewrites only `status:` and `results:` in the file, and checks nothing else moved
"""
from __future__ import annotations

import re
from pathlib import Path

import yaml

STATUSES = ("untested", "testing", "confirmed", "rejected", "needs_more_data")
OPPOSITE = {"long": "short", "short": "long"}


def load(path: Path) -> dict:
    return yaml.safe_load(Path(path).read_text(encoding="utf-8"))


def files(root: Path) -> list[Path]:
    """Every formation file: the library, then discovery candidates."""
    root = Path(root)
    return sorted((root / "formations").glob("*.yaml")) + sorted((root / "formations" / "discovered").glob("*.yaml"))


def horizon(f: dict) -> tuple[str | None, int | None]:
    """(duration, bars) of the claim: one of them is set."""
    c = f["claim"]
    return (str(c["horizon"]), None) if c.get("horizon") else (None, int(c["horizon_bars"]))


def _base(f: dict, sid: str, what: str) -> dict:
    ses = f.get("session") or {}
    dur, bars = horizon(f)
    session = {"timezone": ses.get("timezone", "UTC"), "entry_windows": ses.get("windows") or [["00:00", "23:59"]]}
    session.update({"max_hold": dur} if dur else {"max_hold_bars": bars})
    if ses.get("days"):
        session["days"] = ses["days"]
    indicators = dict(f.get("indicators") or {})
    indicators.setdefault("atr", {"fn": "atr", "length": 14})
    syms = f["market"]["symbols"]
    return {
        "tsf": "1.1",
        "meta": {"id": sid, "version": 1, "name": f["name"], "author": "formationer", "created": "2026-09-30",
                 "scope": {"type": "general"},
                 "description": f"[GENERAL] Works on: {', '.join(syms)}.\n{what}",
                 "tags": [], "lineage": {"parent": None, "origin": "lab", "changes": []}},
        "market": {k: v for k, v in f["market"].items() if k in ("symbols", "timeframes", "context_timeframes")},
        "session": session,
        "params": dict(f.get("params") or {}),
        "indicators": indicators,
    }


def detect_doc(f: dict) -> dict:
    d = _base(f, f"formation_{f['id']}", "Formation detection (the Formationer).")
    d["open"] = {side: {"trigger": cond, "order": {"type": "market"}} for side, cond in f["detect"].items()}
    d["close"] = {"stop_loss": {"atr": 1.0}}
    return d


def trade_sides(f: dict) -> dict[str, str]:
    """{detected side: traded side}: the claim is `with` the detected side or `against` it."""
    flip = f["claim"]["direction"] == "against"
    return {side: OPPOSITE[side] if flip else side for side in f["detect"]}


def trade_doc(f: dict, stop_atr: float = 1.0) -> dict:
    """The claim as a trade: a `stop_atr`-ATR stop (1 by default; wider for the cost-aware bracket, I-015), the
    claimed move as the target, closed at the horizon."""
    d = _base(f, f"formation_{f['id']}_trade", "Formation mini-backtest (the Formationer): its claim as a trade.")
    d["open"] = {trade: {"trigger": f["detect"][side], "order": {"type": "market"}}
                 for side, trade in trade_sides(f).items()}
    dur, bars = horizon(f)
    close = {"stop_loss": {"atr": float(stop_atr)}, "take_profit": {"atr": float(f["claim"]["move_atr"])}}
    close.update({"time_exit": dur} if dur else {"time_exit_bars": bars})
    d["close"] = close
    return d


# ---------------- the verdict, written into the file ----------------
_TOP = re.compile(r"^[^\s#]")


def write_verdict(path: Path, status: str, results: dict | None) -> None:
    """Set `status:` and replace the `results:` block (None = remove it); every other line stays as written
    (comments, flow style). Refuses if anything else would change."""
    if status not in STATUSES:
        raise ValueError(f"status {status!r}: one of {', '.join(STATUSES)}")
    path = Path(path)
    text = path.read_text(encoding="utf-8")
    before = yaml.safe_load(text)
    lines, out, skipping = text.splitlines(), [], False
    for ln in lines:
        if skipping and _TOP.match(ln):
            skipping = False
        if skipping:
            continue
        if ln.startswith("results:"):
            skipping = True
            continue
        if ln.startswith("status:"):
            ln = f"status: {status}"
        out.append(ln)
    while out and not out[-1].strip():
        out.pop()
    if results is not None:
        out += yaml.safe_dump({"results": results}, sort_keys=False, default_flow_style=None, width=110,
                              allow_unicode=True).rstrip("\n").splitlines()
    new = "\n".join(out) + "\n"
    after = yaml.safe_load(new)
    same = {k: v for k, v in before.items() if k not in ("status", "results")}
    if {k: v for k, v in after.items() if k not in ("status", "results")} != same or after.get("status") != status:
        raise ValueError(f"{path.name}: writing the verdict would change more than status and results")
    path.write_text(new, encoding="utf-8")
