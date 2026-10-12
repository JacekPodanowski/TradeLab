"""data/evidence/ledger.jsonl: every test ever run, one line each (docs/EVIDENCE.md §5).

Three kinds of rows:
    trial     a measurement that a multiple-testing correction must count: {pool, subject, p, discovery, ...}.
              `pool` names the set a correction runs over: "evolver:<family>", "formations".
              `discovery: false` = it counts, but can never be a discovery (a neighbour, a screened-out candidate).
    decision  a gate's verdict: {gate, tier, result, why, subject, family, num}
    forward   what a version that passed tier 2 did on the demo: {subject, outcome: good | bad, gate, why}

The evolver's registry.jsonl and the Formationer's tests.jsonl, written before the ledger existed (or by a process
still running older code), are imported on every read (`sync`): each of their rows once, by its source key.
Rows the evolver writes now carry `"ledger": true` and are skipped: their trial is already here.

A trial counted ahead (`ahead: true`, or the discovery scan's `origin: discover` without a p-value: a candidate
counted before any test, formations/discover.py) gives way to its subject's first later trial in the same pool,
which is that test: `pool` leaves it out from then on, so one hypothesis counts once, never twice.
"""
from __future__ import annotations

import json
import os
import uuid
from datetime import datetime, timezone
from pathlib import Path

UTC = timezone.utc
EVOLVER_DISCOVERY = ("candidate", "combo")           # can be findings
EVOLVER_COUNTED = ("candidate", "combo", "neighbour")  # count in the evolver family's FDR (as before the ledger)


def _ahead(r: dict) -> bool:
    """A trial counted before its test (no p-value yet): the discovery scan's candidates."""
    return r.get("p") is None and (bool(r.get("ahead")) or r.get("origin") == "discover")


def _now() -> str:
    return datetime.now(UTC).isoformat(timespec="seconds")


def _read(p: Path) -> list[dict]:
    try:
        text = p.read_text(encoding="utf-8")
    except OSError:
        return []
    out = []
    for ln in text.splitlines():
        if ln.strip():
            try:
                out.append(json.loads(ln))
            except ValueError:
                continue
    return out


class Ledger:
    def __init__(self, data: Path):
        self.data = Path(data)
        self.path = self.data / "evidence" / "ledger.jsonl"

    # ---------------- writing ----------------
    def _append(self, row: dict) -> dict:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(row, default=str) + "\n")
            f.flush()
            os.fsync(f.fileno())
        return row

    def trial(self, pool: str, subject: str, p: float | None, *, discovery: bool = True, at: str | None = None,
              **extra) -> dict:
        return self._append({"kind": "trial", "id": f"T-{uuid.uuid4().hex[:12]}", "at": at or _now(), "pool": pool,
                             "subject": subject, "p": None if p is None else float(p), "discovery": discovery,
                             **extra})

    def decision(self, row: dict) -> dict:
        return self._append({"kind": "decision", "at": _now(), **row})

    def forward(self, subject: str, outcome: str, gate: str, why: str, **extra) -> dict:
        assert outcome in ("good", "bad")
        return self._append({"kind": "forward", "at": _now(), "subject": subject, "outcome": outcome, "gate": gate,
                             "why": why, **extra})

    # ---------------- reading ----------------
    def rows(self, kind: str | None = None) -> list[dict]:
        self.sync()
        rs = _read(self.path)
        return [r for r in rs if kind is None or r.get("kind") == kind]

    def pool(self, pool: str) -> list[dict]:
        """The trials of one pool, in the order they were run; a trial counted ahead leaves once its test is here."""
        rows = [r for r in self.rows("trial") if r.get("pool") == pool]
        tested, out = set(), []
        for r in reversed(rows):
            if not (_ahead(r) and r.get("subject") in tested):
                out.append(r)
            if not _ahead(r):
                tested.add(r.get("subject"))
        return out[::-1]

    def pool_all(self, pool: str) -> list[dict]:
        """Every trial of one pool, those counted ahead and since tested too (what was ever counted)."""
        return [r for r in self.rows("trial") if r.get("pool") == pool]

    def forwards(self) -> list[dict]:
        return self.rows("forward")

    # ---------------- legacy files ----------------
    def sync(self) -> int:
        """Import the rows of the evolver's registry and the Formationer's tests not yet in the ledger. One
        process at a time (a lock file): the worker and the analyzer may read at once."""
        lock = self.data / "evidence" / "sync.lock"
        lock.parent.mkdir(parents=True, exist_ok=True)
        try:
            if lock.exists() and datetime.now(UTC).timestamp() - lock.stat().st_mtime > 120:
                lock.unlink(missing_ok=True)                  # left by a dead process
            fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        except FileExistsError:
            return 0                                          # another process is importing right now
        try:
            return self._sync()
        finally:
            os.close(fd)
            lock.unlink(missing_ok=True)

    def _sync(self) -> int:
        have = {r.get("src") for r in _read(self.path) if r.get("src")}
        new = []
        for i, r in enumerate(_read(self.data / "evolver" / "registry.jsonl")):
            if r.get("ledger") or r.get("role") not in EVOLVER_COUNTED:
                continue
            src = f"evolver/registry.jsonl#{r.get('id') or i}"
            if src in have:
                continue
            new.append({"kind": "trial", "at": r.get("at") or _now(), "pool": f"evolver:{r.get('family')}",
                        "subject": r.get("id") or f"row {i}", "p": r.get("p"), "discovery": r.get("role") in EVOLVER_DISCOVERY,
                        "n": r.get("n"), "effect_r": r.get("d"), "src": src, "role": r.get("role")})
        for i, r in enumerate(_read(self.data / "formations" / "tests.jsonl")):
            src = f"formations/tests.jsonl#{i}"
            if src in have:
                continue
            new.append({"kind": "trial", "at": f"{r.get('date') or ''}T00:00:00+00:00" if r.get("date") else _now(),
                        "pool": "formations", "subject": r.get("id"), "p": r.get("p"), "discovery": True,
                        "n": r.get("n"), "effect": r.get("mean"), "src": src,
                        **{k: r.get(k) for k in ("fingerprint", "period", "days", "mean", "se")}})
        for row in new:
            self._append(row)
        return len(new)
