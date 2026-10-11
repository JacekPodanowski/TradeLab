"""What the evolver keeps in data/evolver/:

    state.json       the search in progress (a step does one backtest, so a search spans many steps) and the
                     searches already done (family, parent, window)
    registry.jsonl   every variant ever tried, one line each, with its p-value: the FDR correction counts them all
    chains.jsonl     every finished climb chain (climb.py, T-69): its rounds, evolutions, check and outcome;
                     report.py turns it into results/EVOLUTIONS.md
    events.jsonl     every event (NEW, PROMOTE, RETIRE, REFUSED, NEEDS_REVIEW, SEARCH): analyzer/evolution.py
                     turns it into the BRIEF's EVOLVER line and SUMMARY's EVOLUTION table
    runs/<id>.json   one backtest result per (variant document, track, period): [[exit time, R], ...], so a
                     restarted search never runs a backtest twice
"""
from __future__ import annotations

import json
import os
import time
from datetime import datetime, timezone
from pathlib import Path

UTC = timezone.utc
LOCK_STALE_S = 1800                 # a step is one backtest (seconds to a few minutes); older = a crashed process


class Store:
    def __init__(self, data: Path):
        self.dir = Path(data) / "evolver"

    # ---------------- files ----------------
    def _write(self, name: str, text: str) -> None:
        p = self.dir / name
        p.parent.mkdir(parents=True, exist_ok=True)
        tmp = p.with_name(f".{p.name}.tmp")
        tmp.write_text(text, encoding="utf-8")
        os.replace(tmp, p)

    def _lines(self, name: str) -> list[dict]:
        try:
            text = (self.dir / name).read_text(encoding="utf-8")
        except OSError:
            return []
        out = []
        for line in text.splitlines():
            try:
                out.append(json.loads(line))
            except ValueError:
                continue
        return out

    def _append(self, name: str, row: dict) -> None:
        self.dir.mkdir(parents=True, exist_ok=True)
        with open(self.dir / name, "a", encoding="utf-8") as f:
            f.write(json.dumps(row, separators=(",", ":"), default=str) + "\n")

    # ---------------- one process at a time ----------------
    def lock(self, stale_s: float = LOCK_STALE_S) -> bool:
        """Take data/evolver/.lock; False while another process holds it (a lock older than stale_s is broken)."""
        self.dir.mkdir(parents=True, exist_ok=True)
        p = self.dir / ".lock"
        try:
            if time.time() - p.stat().st_mtime > stale_s:
                p.unlink(missing_ok=True)
        except OSError:
            pass
        try:
            os.close(os.open(p, os.O_CREAT | os.O_EXCL | os.O_WRONLY))
            return True
        except FileExistsError:
            return False

    def unlock(self) -> None:
        (self.dir / ".lock").unlink(missing_ok=True)

    # ---------------- state ----------------
    def state(self) -> dict:
        try:
            return json.loads((self.dir / "state.json").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return {"search": None, "done": {}, "seq": 0}

    def save(self, state: dict) -> None:
        self._write("state.json", json.dumps(state, indent=1, default=str))

    # ---------------- registry and events ----------------
    def registry(self, family: str | None = None) -> list[dict]:
        rows = self._lines("registry.jsonl")
        return [r for r in rows if family is None or r.get("family") == family]

    def record(self, row: dict) -> dict:
        n = len(self._lines("registry.jsonl")) + 1
        row = {"id": f"X-{n:05d}", **row}
        self._append("registry.jsonl", row)
        return row

    def events(self) -> list[dict]:
        return self._lines("events.jsonl")

    def event(self, kind: str, family: str, now: datetime, **kw) -> dict:
        row = {"at": now.astimezone(UTC).isoformat(timespec="seconds"), "event": kind, "family": family, **kw}
        self._append("events.jsonl", row)
        return row

    def chains(self, family: str | None = None) -> list[dict]:
        return [r for r in self._lines("chains.jsonl") if family is None or r.get("family") == family]

    def chain(self, row: dict) -> dict:
        self._append("chains.jsonl", row)
        return row

    # ---------------- backtest results ----------------
    def run(self, key: str) -> dict | None:
        try:
            return json.loads((self.dir / "runs" / f"{key}.json").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return None

    def keep_run(self, key: str, result: dict) -> None:
        self._write(f"runs/{key}.json", json.dumps(result, separators=(",", ":")))

    def drop_run(self, key: str) -> None:
        """A result nobody reads again (a finished null chain's: climb.py, T-82)."""
        (self.dir / "runs" / f"{key}.json").unlink(missing_ok=True)
