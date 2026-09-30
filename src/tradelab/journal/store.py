"""Import: the raw Trader rows in `trader_journal` -> the typed tables (schema.py), from a cursor per Trader
database, so every row is imported once and an import can be repeated safely.

The hash registry: the Trader reports the sha256 of every strategy file it loads (event TRADING_LOADED,
`versions`). A version keeps one hash for life once it has traded; a new hash for a traded version is
E_HASH_CHANGED (the numbers of that version would mix two different strategies).
"""
from __future__ import annotations

import json

from sqlalchemy import func, select, update
from sqlalchemy.dialects import postgresql, sqlite
from sqlalchemy.engine import Engine

from ..sync.labdb import journal as raw
from .schema import TYPED, cursor, meta, trades, variants

SRC = ("node", "store_id", "seq", "time")
BATCH = 20_000


class Journal:
    def __init__(self, engine: Engine):
        self.engine = engine
        meta.create_all(engine)

    def _insert(self, table):
        d = postgresql if self.engine.dialect.name == "postgresql" else sqlite
        return d.insert(table).on_conflict_do_nothing()

    @staticmethod
    def values(table, row, d: dict) -> dict:
        """One typed row: the table's columns taken from the row's data, the rest kept in `data`."""
        out = {"node": row.node, "store_id": row.store_id, "seq": row.seq, "time": row.time}
        taken = set()
        for col in table.columns:
            if col.name in SRC or col.name == "data":
                continue
            v = d.get(col.name)
            if col.name == "position_id" and v is None:
                v = row.ref
            if isinstance(v, (dict, list)):
                v = json.dumps(v, sort_keys=True)
            out[col.name] = v
            taken.add(col.name)
        out["data"] = json.dumps({k: v for k, v in d.items() if k not in taken}, sort_keys=True, default=str)
        return out

    def sync(self) -> dict:
        """Import every new raw row. Returns {"rows": n, "hash_changed": [...], "new_versions": [...]}."""
        done, changed, new = 0, [], []
        with self.engine.connect() as c:
            stores = c.execute(select(raw.c.node, raw.c.store_id).distinct()).all()
        for node, store_id in stores:
            while True:
                with self.engine.connect() as c:
                    after = c.execute(select(cursor.c.seq).where(cursor.c.node == node, cursor.c.store_id == store_id)
                                      ).scalar_one_or_none() or 0
                    rows = c.execute(select(raw).where(raw.c.node == node, raw.c.store_id == store_id, raw.c.seq > after)
                                     .order_by(raw.c.seq).limit(BATCH)).all()
                if not rows:
                    break
                batch: dict = {}
                with self.engine.begin() as c:
                    for r in rows:
                        d = json.loads(r.data)
                        table = TYPED.get(r.kind)
                        if table is not None:
                            batch.setdefault(table, []).append(self.values(table, r, d))
                        if r.kind == "event" and d.get("code") == "TRADING_LOADED":
                            ch, nw = self._register(c, d.get("versions") or {}, r.time, node, batch.get(trades, []))
                            changed += ch
                            new += nw
                    for table, vals in batch.items():
                        c.execute(self._insert(table), vals)
                    last = rows[-1].seq
                    c.execute(self._insert(cursor), [{"node": node, "store_id": store_id, "seq": last}])
                    c.execute(update(cursor).where(cursor.c.node == node, cursor.c.store_id == store_id).values(seq=last))
                done += len(rows)
        return {"rows": done, "hash_changed": changed, "new_versions": new}

    def _register(self, c, versions: dict, time: str, node: str, pending: list) -> tuple[list[dict], list[str]]:
        changed, new = [], []
        for strategy, sha in versions.items():
            known = {r.sha256 for r in c.execute(select(variants.c.sha256).where(variants.c.strategy == strategy))}
            if sha in known:
                c.execute(update(variants).where(variants.c.strategy == strategy, variants.c.sha256 == sha)
                          .values(last_seen=time))
                continue
            c.execute(self._insert(variants), [{"strategy": strategy, "sha256": sha, "first_seen": time, "last_seen": time,
                                                "node": node}])
            if not known:
                new.append(strategy)
                continue
            traded = c.execute(select(func.count()).select_from(trades).where(trades.c.strategy == strategy)).scalar_one()                 + sum(1 for t in pending if t["strategy"] == strategy)             # trades earlier in this batch
            changed.append({"strategy": strategy, "sha256": sha, "before": sorted(known), "traded": traded, "time": time})
        return changed, new
