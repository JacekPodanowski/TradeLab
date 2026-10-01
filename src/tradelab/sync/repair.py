"""Repair trade rows an older reconciler wrote wrong (IDEAS I-014, T-33): rebuild every closed trade in the Lab's
journal from the broker's deals, list what differs, and correct it only on request.

The trades live in the Lab's journal: the Trader deletes its copy once the Lab has acknowledged it (+ keep_days),
and the Lab reaches the broker only through the Trader (one token pair per app), so the deals come from the
Trader's read-only `GET /deals` route. Journal rows are never edited (they are what the Trader sent, checked by
the acknowledgement's checksum): a correction goes to the table `trade_fixes`, which `journal.read.trades` applies,
so the analyzer, the panel and the calibrator read the corrected figures.

Only what the deals decide is rebuilt, the way the reconciler computes it (`execution.trading.close_figures`):
the exit price, exit time, P/L, commission, R and price R. The exit reason stays as recorded.

    tradelab trader repair-trades [--trader primary] [--since DAY]           a dry run: what differs
    tradelab trader repair-trades --write                                    + correct it (backup first)
"""
from __future__ import annotations

import json
import os
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable, Iterable

from sqlalchemy import delete, select
from sqlalchemy.engine import Engine

from ..broker.base import Deal
from ..execution.trading import close_figures
from ..journal import read
from ..journal.schema import meta, trade_fixes

UTC = timezone.utc
FIELDS = ("exit", "exit_time", "pnl", "commission", "r", "price_r")


def deal_from(d: dict) -> Deal:
    """A deal as the Trader's /deals route sends it (time as ISO text) -> the broker's Deal."""
    t = datetime.fromisoformat(str(d["time"]).replace("Z", "+00:00"))
    return Deal(**{**d, "time": t if t.tzinfo else t.replace(tzinfo=UTC)})


def deal_dict(d: Deal) -> dict:
    return {**d.__dict__, "time": d.time.astimezone(UTC).isoformat()}


def _differs(field: str, old, new) -> bool:
    if old is None or new is None:
        return (old is None) != (new is None)
    if field == "exit_time":
        return _ts(old) != _ts(new)
    tol = {"exit": 1e-9 * max(1.0, abs(float(new))), "pnl": 0.005, "commission": 0.005}.get(field, 0.00005)
    return abs(float(old) - float(new)) > tol


def _ts(v) -> float:
    t = datetime.fromisoformat(str(v).replace("Z", "+00:00"))
    return (t if t.tzinfo else t.replace(tzinfo=UTC)).timestamp()


def plan(engine: Engine, deals_for: Callable[[str], Iterable[Deal]], since: str | None = None) -> dict:
    """Compare every closed trade with what its deals say. Reads the trades with the fixes already applied, so a
    second run after `apply` finds nothing new. Returns {checked, changes, no_deals, failed, days}."""
    rows = read.trades(engine, since=since)
    changes, missing, failed = [], [], []
    for t in rows:
        pid = t.get("position_id")
        if not pid:
            continue
        try:
            deals = list(deals_for(str(pid)))
        except Exception as e:                                   # noqa: BLE001 - one position must not stop the rest
            failed.append({"position_id": pid, "error": str(e)[:200]})
            continue
        fig = close_figures(t, deals)
        if fig is None:
            missing.append(pid)                                  # older than the broker's deal history
            continue
        diff = {f: [t.get(f), fig[f]] for f in FIELDS if _differs(f, t.get(f), fig[f])}
        if diff:
            changes.append({"node": t["node"], "store_id": t["store_id"], "seq": t["seq"], "position_id": pid,
                            "strategy": t.get("strategy"), "symbol": t.get("symbol"), "diff": diff})
    return {"checked": len(rows), "changes": changes, "no_deals": missing, "failed": failed,
            "days": day_moves(rows, changes)}


def day_moves(rows: list[dict], changes: list[dict]) -> dict[str, float]:
    """How each UTC day's P/L total moves (a trade booked on its real close day can move between two days)."""
    by_key = {(r["node"], r["store_id"], r["seq"]): r for r in rows}
    moves: dict[str, float] = {}
    for c in changes:
        r = by_key[(c["node"], c["store_id"], c["seq"])]
        old_day, old_pnl = str(r.get("exit_time"))[:10], float(r.get("pnl") or 0)
        new = {k: v[1] for k, v in c["diff"].items()}
        new_day = str(new.get("exit_time", r.get("exit_time")))[:10]
        new_pnl = float(new.get("pnl", r.get("pnl")) or 0)
        moves[old_day] = moves.get(old_day, 0.0) - old_pnl
        moves[new_day] = moves.get(new_day, 0.0) + new_pnl
    return {d: round(v, 2) for d, v in sorted(moves.items()) if abs(v) >= 0.005}


@contextmanager
def _lock(path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    except FileExistsError:
        raise RuntimeError(f"another repair is running ({path}); delete it if none is") from None
    try:
        os.write(fd, str(os.getpid()).encode())
        os.close(fd)
        yield
    finally:
        path.unlink(missing_ok=True)


def apply(engine: Engine, changes: list[dict], data: Path, why: str = "repair-trades") -> dict:
    """Write the corrections to `trade_fixes` (one row per trade; a later fix of the same trade merges into it and
    keeps the first `before`). The table is backed up to data/lab/ first. Returns {written, backup}."""
    meta.create_all(engine)
    data = Path(data)
    stamp = datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ")
    with _lock(data / "lab" / "repair.lock"):
        with engine.connect() as c:
            current = [dict(r) for r in c.execute(select(trade_fixes)).mappings().all()]
        backup = data / "lab" / f"trade_fixes-{stamp}.jsonl"
        backup.write_text("".join(json.dumps(r, sort_keys=True) + "\n" for r in current), encoding="utf-8")
        have = {(r["node"], r["store_id"], r["seq"]): r for r in current}
        rows = []
        for ch in changes:
            key = (ch["node"], ch["store_id"], ch["seq"])
            prev = have.get(key)
            fields = {**json.loads(prev["fields"]), **{k: v[1] for k, v in ch["diff"].items()}} if prev else \
                {k: v[1] for k, v in ch["diff"].items()}
            before = {**{k: v[0] for k, v in ch["diff"].items()}, **json.loads(prev["before"])} if prev else \
                {k: v[0] for k, v in ch["diff"].items()}
            rows.append({"node": key[0], "store_id": key[1], "seq": key[2], "position_id": str(ch["position_id"]),
                         "fixed_at": datetime.now(UTC).isoformat(timespec="seconds"), "why": why,
                         "fields": json.dumps(fields, sort_keys=True), "before": json.dumps(before, sort_keys=True)})
        with engine.begin() as c:
            for r in rows:
                c.execute(delete(trade_fixes).where(trade_fixes.c.node == r["node"], trade_fixes.c.store_id == r["store_id"],
                                                    trade_fixes.c.seq == r["seq"]))
            if rows:
                c.execute(trade_fixes.insert(), rows)
    return {"written": len(rows), "backup": str(backup)}


def report(p: dict, limit: int = 50) -> str:
    """The dry run's text: one line per field that differs, then the days whose totals move."""
    out = [f"checked {p['checked']} closed trades: {len(p['changes'])} differ, {len(p['no_deals'])} without deals at the "
           f"broker, {len(p['failed'])} failed to load"]
    for c in p["changes"][:limit]:
        what = "; ".join(f"{k} {v[0]} -> {v[1]}" for k, v in c["diff"].items())
        out.append(f"  {c['position_id']} {c.get('strategy') or ''} {c.get('symbol') or ''}: {what}")
    if len(p["changes"]) > limit:
        out.append(f"  … and {len(p['changes']) - limit} more")
    if p["days"]:
        out.append("day totals that move: " + ", ".join(f"{d} {v:+.2f}" for d, v in p["days"].items()))
    for f in p["failed"][:10]:
        out.append(f"  failed {f['position_id']}: {f['error']}")
    return "\n".join(out)
