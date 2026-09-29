"""The Trader's journal: one SQLite file that holds only what the Lab hasn't collected yet.

Every row gets a growing `seq`. The Lab downloads rows after its last seq, stores them, and then
acknowledges (upto, count, sha256) for the rows since the previous acknowledgement. Only a matching
acknowledgement moves `acked_upto`; clean-up then deletes acknowledged rows, except:
  - rows of positions that are still open (their `ref` is in open_refs), and
  - the last `keep_days` (the daily-loss and safety limits need them).
A Trader never deletes rows the Lab hasn't acknowledged, even when the disk fills up.

`store_id` is random per database file: if the volume is ever recreated, seq restarts at 1 under a new
store_id, so the Lab can't confuse the two.
"""
from __future__ import annotations

import hashlib
import json
import sqlite3
import threading
import uuid
from datetime import datetime, timedelta, timezone
from pathlib import Path

UTC = timezone.utc
SCHEMA = """
CREATE TABLE IF NOT EXISTS meta (key TEXT PRIMARY KEY, value TEXT);
CREATE TABLE IF NOT EXISTS journal (seq INTEGER PRIMARY KEY AUTOINCREMENT, time TEXT NOT NULL, kind TEXT NOT NULL,
                                    ref TEXT, data TEXT NOT NULL);
CREATE INDEX IF NOT EXISTS journal_time ON journal(time);
CREATE TABLE IF NOT EXISTS open_refs (ref TEXT PRIMARY KEY);
CREATE TABLE IF NOT EXISTS seen (key TEXT PRIMARY KEY, time TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS tracked (position_id TEXT PRIMARY KEY, data TEXT NOT NULL);
"""


class AckMismatch(ValueError):
    pass


def now_iso() -> str:
    return datetime.now(UTC).isoformat(timespec="milliseconds")


def canonical(row: dict) -> str:
    """The exact text both sides hash: one JSON object per row."""
    return json.dumps({k: row[k] for k in ("seq", "time", "kind", "ref", "data")}, sort_keys=True, separators=(",", ":"))


def digest(rows: list[dict]) -> tuple[int, str]:
    h = hashlib.sha256()
    for r in rows:
        h.update(canonical(r).encode())
        h.update(b"\n")
    return len(rows), h.hexdigest()


class TraderStore:
    def __init__(self, path: Path, keep_days: float = 2.0):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.keep_days = keep_days
        self.lock = threading.Lock()
        self.db = sqlite3.connect(self.path, check_same_thread=False, isolation_level=None)
        self.db.execute("PRAGMA journal_mode=WAL")
        self.db.execute("PRAGMA synchronous=NORMAL")
        self.db.executescript(SCHEMA)
        if not self.get("store_id"):
            self.set("store_id", uuid.uuid4().hex[:12])
            self.set("acked_upto", "0")

    def close(self) -> None:
        with self.lock:
            self.db.close()

    # ---------------- meta ----------------
    def get(self, key: str, default: str | None = None) -> str | None:
        with self.lock:
            row = self.db.execute("SELECT value FROM meta WHERE key=?", (key,)).fetchone()
        return row[0] if row else default

    def set(self, key: str, value) -> None:
        with self.lock:
            self.db.execute("INSERT INTO meta(key, value) VALUES(?, ?) ON CONFLICT(key) DO UPDATE SET value=excluded.value",
                            (key, None if value is None else str(value)))

    @property
    def store_id(self) -> str:
        return self.get("store_id")

    @property
    def acked_upto(self) -> int:
        return int(self.get("acked_upto", "0"))

    # ---------------- journal ----------------
    def add(self, kind: str, data: dict, ref: str | None = None, time: str | None = None) -> int:
        with self.lock:
            cur = self.db.execute("INSERT INTO journal(time, kind, ref, data) VALUES(?, ?, ?, ?)",
                                  (time or now_iso(), kind, ref, json.dumps(data, sort_keys=True, default=str)))
            return cur.lastrowid

    def seen(self, key: str) -> bool:
        """Record `key` (e.g. a deal id); True if it was already recorded."""
        with self.lock:
            cur = self.db.execute("INSERT OR IGNORE INTO seen(key, time) VALUES(?, ?)", (key, now_iso()))
            return cur.rowcount == 0

    def rows(self, after: int = 0, limit: int = 10_000, upto: int | None = None) -> list[dict]:
        sql, args = "SELECT seq, time, kind, ref, data FROM journal WHERE seq > ?", [after]
        if upto is not None:
            sql += " AND seq <= ?"
            args.append(upto)
        sql += " ORDER BY seq LIMIT ?"
        args.append(limit)
        with self.lock:
            got = self.db.execute(sql, args).fetchall()
        return [{"seq": s, "time": t, "kind": k, "ref": r, "data": json.loads(d)} for s, t, k, r, d in got]

    def last_seq(self) -> int:
        with self.lock:
            return self.db.execute("SELECT COALESCE(MAX(seq), 0) FROM journal").fetchone()[0]

    def set_open_refs(self, refs) -> None:
        with self.lock:
            self.db.execute("BEGIN")
            self.db.execute("DELETE FROM open_refs")
            self.db.executemany("INSERT INTO open_refs(ref) VALUES(?)", [(str(r),) for r in refs])
            self.db.execute("COMMIT")

    # ---------------- positions TradeLab opened (execution state the broker doesn't keep) ----------------
    def track_put(self, position_id: str, data: dict) -> None:
        with self.lock:
            self.db.execute("INSERT INTO tracked(position_id, data) VALUES(?, ?) ON CONFLICT(position_id) DO UPDATE "
                            "SET data=excluded.data", (str(position_id), json.dumps(data, sort_keys=True, default=str)))

    def tracked(self) -> dict[str, dict]:
        with self.lock:
            got = self.db.execute("SELECT position_id, data FROM tracked").fetchall()
        return {p: json.loads(d) for p, d in got}

    def track_drop(self, position_id: str) -> None:
        with self.lock:
            self.db.execute("DELETE FROM tracked WHERE position_id=?", (str(position_id),))

    # ---------------- acknowledge + clean up ----------------
    def ack(self, upto: int, count: int, sha256: str, now: datetime | None = None) -> dict:
        prev = self.acked_upto
        if upto < prev:
            raise AckMismatch(f"upto {upto} is behind the last acknowledgement {prev}")
        if upto > self.last_seq():
            raise AckMismatch(f"upto {upto} is beyond the last row {self.last_seq()}")
        n, h = digest(self.rows(after=prev, limit=10**9, upto=upto))
        if (n, h) != (count, sha256):
            raise AckMismatch(f"rows {prev + 1}..{upto}: Trader has {n} rows / {h[:12]}, Lab says {count} / {sha256[:12]}")
        self.set("acked_upto", upto)
        self.set("last_ack_at", now_iso())
        deleted = self.cleanup(now)
        return {"acked_upto": upto, "deleted": deleted, "rows_left": self.count()}

    def cleanup(self, now: datetime | None = None) -> int:
        cutoff = ((now or datetime.now(UTC)) - timedelta(days=self.keep_days)).isoformat(timespec="milliseconds")
        with self.lock:
            cur = self.db.execute(
                "DELETE FROM journal WHERE seq <= ? AND time < ? AND (ref IS NULL OR ref NOT IN (SELECT ref FROM open_refs))",
                (self.acked_upto_nolock(), cutoff))
            self.db.execute("DELETE FROM seen WHERE time < ?",
                            (((now or datetime.now(UTC)) - timedelta(days=30)).isoformat(timespec="milliseconds"),))
            return cur.rowcount

    def acked_upto_nolock(self) -> int:
        row = self.db.execute("SELECT value FROM meta WHERE key='acked_upto'").fetchone()
        return int(row[0]) if row else 0

    def count(self) -> int:
        with self.lock:
            return self.db.execute("SELECT COUNT(*) FROM journal").fetchone()[0]

    def stats(self) -> dict:
        acked = self.acked_upto
        with self.lock:
            oldest = self.db.execute("SELECT MIN(time) FROM journal WHERE seq > ?", (acked,)).fetchone()[0]
            uncollected = self.db.execute("SELECT COUNT(*) FROM journal WHERE seq > ?", (acked,)).fetchone()[0]
            rows = self.db.execute("SELECT COUNT(*) FROM journal").fetchone()[0]
            last = self.db.execute("SELECT COALESCE(MAX(seq), 0) FROM journal").fetchone()[0]
        size = sum(p.stat().st_size for p in self.path.parent.glob(self.path.name + "*") if p.exists())
        return {"rows": rows, "uncollected": uncollected, "oldest_uncollected": oldest, "last_seq": last,
                "acked_upto": acked, "last_ack_at": self.get("last_ack_at"), "db_bytes": size}
