"""What the analyzer reads (TODO.md §3 contracts): lists of dicts, oldest first. Each dict holds the table's
columns plus everything else the Trader wrote for that row (from `data`); columns win on a name clash.

    from tradelab.journal import read
    read.trades(engine, since="2026-10-01", strategy="london_breakout@v1")
"""
from __future__ import annotations

import json

from sqlalchemy import select
from sqlalchemy.engine import Engine

from .schema import decisions as _decisions, equity as _equity, events as _events, meta, opens as _opens, \
    orders as _orders, trade_fixes as _fixes, trades as _trades, variants as _variants


def _rows(engine: Engine, table, since: str | None, time_col: str = "time", keep=None, **where) -> list[dict]:
    """`keep(row) -> bool`: only the rows it keeps are held; the rest are read in batches and let go (T-162: a month
    of decisions is far more than the few signal rows a report needs)."""
    meta.create_all(engine)
    q = select(table)
    if since:
        q = q.where(table.c[time_col] >= since)
    for k, v in where.items():
        if v is not None:
            q = q.where(table.c[k] == v)
    q = q.order_by(table.c[time_col], table.c.seq) if "seq" in table.c else q
    out = []
    with engine.connect() as c:
        for r in c.execution_options(yield_per=2000).execute(q).mappings():
            r = dict(r)
            extra = json.loads(r.pop("data") or "{}") if "data" in r else {}
            row = {**extra, **r}
            if keep is None or keep(row):
                out.append(row)
    return out


def trades(engine: Engine, since: str | None = None, strategy: str | None = None, key: str | None = None,
           symbol: str | None = None) -> list[dict]:
    """Closed trades, by exit time (`since` = exit time). A trade `trader repair-trades` corrected (table
    trade_fixes, I-014) carries the corrected figures and `fixed: True`; the journal row itself is never edited."""
    meta.create_all(engine)
    with engine.connect() as c:
        fixes = {(r.node, r.store_id, r.seq): json.loads(r.fields) for r in c.execute(select(_fixes)).all()}
    if not fixes:
        return _rows(engine, _trades, since, "exit_time", strategy=strategy, key=key, symbol=symbol)
    rows = _rows(engine, _trades, None, "exit_time", strategy=strategy, key=key, symbol=symbol)
    for r in rows:
        f = fixes.get((r["node"], r["store_id"], r["seq"]))
        if f:
            r.update(f, fixed=True)
    if since:                                                  # a fix can move a trade to its real close day
        rows = [r for r in rows if (r.get("exit_time") or "") >= since]
    return sorted(rows, key=lambda r: (r.get("exit_time") or "", r["seq"]))


def decisions(engine: Engine, since: str | None = None, key: str | None = None, outcome: str | None = None,
              signals: bool = False) -> list[dict]:
    """`signals`: only the decisions that reached the order checks (they carry a stop, `sl`)."""
    return _rows(engine, _decisions, since, key=key, outcome=outcome, keep=(lambda d: "sl" in d) if signals else None)


def orders(engine: Engine, since: str | None = None, key: str | None = None, keep=None) -> list[dict]:
    return _rows(engine, _orders, since, keep=keep, key=key)


def opens(engine: Engine, since: str | None = None, key: str | None = None) -> list[dict]:
    return _rows(engine, _opens, since, key=key)


def events(engine: Engine, since: str | None = None, code: str | None = None) -> list[dict]:
    return _rows(engine, _events, since, code=code)


def equity(engine: Engine, since: str | None = None) -> list[dict]:
    return _rows(engine, _equity, since)


def variants(engine: Engine) -> list[dict]:
    """The hash registry: one row per (strategy version, file sha256) ever loaded by a Trader."""
    meta.create_all(engine)
    with engine.connect() as c:
        return [dict(r) for r in c.execute(select(_variants).order_by(_variants.c.strategy, _variants.c.first_seen))
                .mappings().all()]
