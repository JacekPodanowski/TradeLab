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
    orders as _orders, trades as _trades, variants as _variants


def _rows(engine: Engine, table, since: str | None, time_col: str = "time", **where) -> list[dict]:
    meta.create_all(engine)
    q = select(table)
    if since:
        q = q.where(table.c[time_col] >= since)
    for k, v in where.items():
        if v is not None:
            q = q.where(table.c[k] == v)
    q = q.order_by(table.c[time_col], table.c.seq) if "seq" in table.c else q
    with engine.connect() as c:
        got = c.execute(q).mappings().all()
    out = []
    for r in got:
        r = dict(r)
        extra = json.loads(r.pop("data") or "{}") if "data" in r else {}
        out.append({**extra, **r})
    return out


def trades(engine: Engine, since: str | None = None, strategy: str | None = None, key: str | None = None,
           symbol: str | None = None) -> list[dict]:
    """Closed trades, by exit time (`since` = exit time)."""
    return _rows(engine, _trades, since, "exit_time", strategy=strategy, key=key, symbol=symbol)


def decisions(engine: Engine, since: str | None = None, key: str | None = None, outcome: str | None = None) -> list[dict]:
    return _rows(engine, _decisions, since, key=key, outcome=outcome)


def orders(engine: Engine, since: str | None = None, key: str | None = None) -> list[dict]:
    return _rows(engine, _orders, since, key=key)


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
