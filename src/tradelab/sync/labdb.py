"""The Lab's copy of every Trader's journal: the full history, never deleted.

Postgres in Docker (the `db` service); SQLite when no Postgres password is set (local runs, tests).
Rows are keyed (node, store_id, seq), so downloading the same rows twice changes nothing.
"""
from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Mapping
from urllib.parse import quote_plus

from sqlalchemy import BigInteger, Column, MetaData, String, Table, Text, create_engine, func, select
from sqlalchemy.dialects import postgresql, sqlite

from ..node.store import digest, now_iso

meta = MetaData()
journal = Table(
    "trader_journal", meta,
    Column("node", String(64), primary_key=True),
    Column("store_id", String(32), primary_key=True),
    Column("seq", BigInteger, primary_key=True),
    Column("time", String(40), nullable=False, index=True),
    Column("kind", String(32), nullable=False, index=True),
    Column("ref", String(64)),
    Column("data", Text, nullable=False),
    Column("imported_at", String(40), nullable=False),
)


def db_url(env: Mapping[str, str] | None = None, data: Path | None = None) -> str:
    env = os.environ if env is None else env
    if env.get("LAB_DB_URL"):
        return env["LAB_DB_URL"]
    if env.get("POSTGRES_PASSWORD"):
        return "postgresql+psycopg://{u}:{p}@{h}:{port}/{d}".format(
            u=quote_plus(env.get("POSTGRES_USER", "tradelab")), p=quote_plus(env["POSTGRES_PASSWORD"]),
            h=env.get("POSTGRES_HOST", "db"), port=env.get("POSTGRES_PORT", "5432"), d=env.get("POSTGRES_DB", "tradelab"))
    path = (data or Path("data")) / "lab" / "lab.db"
    path.parent.mkdir(parents=True, exist_ok=True)
    return f"sqlite:///{path.as_posix()}"


class LabDB:
    def __init__(self, url: str):
        self.engine = create_engine(url, pool_pre_ping=True, future=True)
        meta.create_all(self.engine)

    def _insert(self):
        d = postgresql if self.engine.dialect.name == "postgresql" else sqlite
        return d.insert(journal).on_conflict_do_nothing()

    def store(self, node: str, store_id: str, rows: list[dict]) -> int:
        if not rows:
            return 0
        stamp = now_iso()
        values = [{"node": node, "store_id": store_id, "seq": r["seq"], "time": r["time"], "kind": r["kind"],
                   "ref": r["ref"], "data": json.dumps(r["data"], sort_keys=True), "imported_at": stamp} for r in rows]
        with self.engine.begin() as c:
            res = c.execute(self._insert(), values)
        return res.rowcount if res.rowcount is not None and res.rowcount >= 0 else len(values)

    def max_seq(self, node: str, store_id: str) -> int:
        with self.engine.connect() as c:
            return c.execute(select(func.coalesce(func.max(journal.c.seq), 0))
                             .where(journal.c.node == node, journal.c.store_id == store_id)).scalar_one()

    def rows(self, node: str, store_id: str, after: int, upto: int) -> list[dict]:
        with self.engine.connect() as c:
            got = c.execute(select(journal.c.seq, journal.c.time, journal.c.kind, journal.c.ref, journal.c.data)
                            .where(journal.c.node == node, journal.c.store_id == store_id,
                                   journal.c.seq > after, journal.c.seq <= upto).order_by(journal.c.seq)).all()
        return [{"seq": s, "time": t, "kind": k, "ref": r, "data": json.loads(d)} for s, t, k, r, d in got]

    def digest(self, node: str, store_id: str, after: int, upto: int) -> tuple[int, str]:
        return digest(self.rows(node, store_id, after, upto))

    def count(self, node: str | None = None, kind: str | None = None) -> int:
        q = select(func.count()).select_from(journal)
        if node:
            q = q.where(journal.c.node == node)
        if kind:
            q = q.where(journal.c.kind == kind)
        with self.engine.connect() as c:
            return c.execute(q).scalar_one()
