"""The Lab keeps its own bar cache current (T-07, docs/RESEARCH.md -> Bar data, docs/BROKER.md -> Who logs in).

- The bar source: the Trader's GET /bars. There is one broker token pair (one per Open API app) and the
  Trader holds it; the Lab never logs in to the broker itself, or the two would renew the pair against each
  other (docs/BROKER.md -> Who logs in). A top-up is a few small requests an hour.
- The hourly top-up (`run`): every active symbol, the M1 minutes missing from the end of its cache up to now.
  The research worker runs it every hour even while research is paused: it is a handful of small requests.
- The stale-data check (`check`): a symbol whose cache ends more than 2 h ago while its market has been open
  for those 2 h is an alert (data/lab/alerts.jsonl, the panel) and a line in HEALTH.md.
"""
from __future__ import annotations

import json
import logging
import os
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Mapping
from zoneinfo import ZoneInfo

log = logging.getLogger("tradelab.topup")
UTC = timezone.utc
EVERY = timedelta(hours=1)
RETRY = timedelta(minutes=5)                # after a top-up where every symbol failed (the source was away)
STALE_AFTER = timedelta(hours=2)
MARGIN = timedelta(minutes=2)               # the last closed minutes may still be forming at the broker
NY = ZoneInfo("America/New_York")


# ---------------- the top-up ----------------
def state_path(data: Path) -> Path:
    return Path(data) / "research" / "topup.json"


def read_state(data: Path) -> dict:
    try:
        return json.loads(state_path(data).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def _save(data: Path, st: dict) -> None:
    p = state_path(data)
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(".tmp")
    tmp.write_text(json.dumps(st, indent=1), encoding="utf-8")
    os.replace(tmp, p)


def cache_end(coverage: list[list[float]]) -> datetime | None:
    return datetime.fromtimestamp(max(e for _, e in coverage), UTC) if coverage else None


def due(data: Path, now: datetime) -> bool:
    st = read_state(data)
    last = st.get("last_run")
    if last is None:
        return True
    failed = bool(st.get("symbols")) and all(r.get("error") for r in st["symbols"].values())
    return now - datetime.fromisoformat(last) >= (RETRY if failed else EVERY)


LOCK_STALE = timedelta(minutes=30)


class Busy(RuntimeError):
    """Another top-up (the worker's, or `tradelab research topup`) is running."""


class _Lock:
    """One top-up at a time across processes (the research container and a shell share data/): both would
    rewrite the same month files."""

    def __init__(self, data: Path):
        self.p = Path(data) / "research" / "topup.lock"

    def __enter__(self):
        self.p.parent.mkdir(parents=True, exist_ok=True)
        try:
            if datetime.now(UTC).timestamp() - self.p.stat().st_mtime > LOCK_STALE.total_seconds():
                self.p.unlink()                                                 # left by a killed process
        except OSError:
            pass
        try:
            os.close(os.open(self.p, os.O_CREAT | os.O_EXCL | os.O_WRONLY))
        except FileExistsError:
            raise Busy("another top-up is running") from None
        return self

    def __exit__(self, *a):
        self.p.unlink(missing_ok=True)


PACE_S = 0.75                               # between two broker calls of a top-up (the broker rate-limits with 503)
RETRIES = 4                                 # extra tries on a 503 per call, then the symbol fails and waits for the next run
BACKOFF_S, BACKOFF_CAP_S = 2.0, 30.0


class PacedSource:
    """Wraps a bar source for the top-up: a pause before every call and, on a 503 (rate limited), an exponential
    backoff with jitter, capped, a bounded number of times. Other errors pass through unchanged."""

    def __init__(self, source, pace=PACE_S, retries=RETRIES, sleep=None, rand=None, clock=None):
        import random
        import time
        self.source, self.name = source, source.name
        self.pace, self.retries = pace, retries
        self.sleep, self.rand, self.clock = sleep or time.sleep, rand or random.random, clock or time.monotonic
        self._last: float | None = None

    def fetch(self, symbol, tf, start, end):
        from ..sync.client import TraderError
        for attempt in range(self.retries + 1):
            if self._last is not None:
                wait = self.pace - (self.clock() - self._last)
                if wait > 0:
                    self.sleep(wait)
            try:
                return self.source.fetch(symbol, tf, start, end)
            except TraderError as e:
                if e.status != 503 or attempt >= self.retries:
                    raise
                delay = min(BACKOFF_CAP_S, BACKOFF_S * 2 ** attempt) * (0.5 + self.rand() / 2)
                log.info("top-up %s: rate limited (503), retry %d in %.1f s", symbol, attempt + 1, delay)
                self.sleep(delay)
            finally:
                self._last = self.clock()
        raise AssertionError("unreachable")


def run(root: Path, data: Path, cache, now: datetime | None = None, symbols: list[str] | None = None) -> dict:
    """Fetch every active symbol's missing M1 minutes from the end of its cache up to now. A symbol without any
    cache is left to scripts/history_download.py. Returns {symbol: {added, until, error}}; Busy when another
    top-up is running."""
    with _Lock(data):
        orig = getattr(cache, "source", None)
        if orig is not None and hasattr(orig, "fetch") and not isinstance(orig, PacedSource):
            cache.source = PacedSource(orig)
        try:
            return _run(root, data, cache, now, symbols)
        finally:
            if orig is not None:
                cache.source = orig


def _run(root: Path, data: Path, cache, now: datetime | None, symbols: list[str] | None) -> dict:
    from ..symbols import active_symbols
    now = (now or datetime.now(UTC)).astimezone(UTC)
    symbols = symbols if symbols is not None else sorted(active_symbols(root) or [])
    from ..sync.client import TraderUnreachable
    out, away = {}, None
    for sym in symbols:
        if away:                                                                # the source is gone: don't wait again
            out[sym] = {"added": 0, "until": None, "error": f"skipped: {away}"[:200]}
            continue
        start = cache_end(cache.coverage(sym))
        if start is None:
            out[sym] = {"added": 0, "until": None, "error": "no history yet (scripts/history_download.py)"}
            continue
        try:
            added = cache.ensure(sym, "M1", start, now - MARGIN)
            out[sym] = {"added": added, "until": cache_end(cache.coverage(sym)).isoformat(timespec="seconds"), "error": None}
        except Exception as e:                                                  # one symbol must not stop the rest
            log.warning("top-up %s: %s: %s", sym, type(e).__name__, e)
            out[sym] = {"added": 0, "until": start.isoformat(timespec="seconds"), "error": f"{type(e).__name__}: {e}"[:200]}
            if isinstance(e, TraderUnreachable):
                away = f"{type(e).__name__}"
    st = read_state(data)
    st.update(last_run=now.isoformat(timespec="seconds"), symbols=out)
    _save(data, st)
    return out


# ---------------- the stale-data check ----------------
def market_open(symbol: str, t: datetime) -> bool:
    """Is the symbol's market open at `t`? Crypto: always. The rest: Sunday 17:00 to Friday 17:00 New York
    (the broker's week; daily breaks under an hour don't matter against a 2-hour limit)."""
    from ..symbols import UTC_DAY_SYMBOLS
    if symbol in UTC_DAY_SYMBOLS:
        return True
    ny = t.astimezone(NY)
    wd, hm = ny.weekday(), ny.hour * 60 + ny.minute
    return not (wd == 5 or (wd == 4 and hm >= 17 * 60) or (wd == 6 and hm < 17 * 60))


def stale(symbol: str, end: datetime | None, now: datetime) -> bool:
    """Behind by more than STALE_AFTER while the market has been open all that time."""
    return (end is not None and now - end > STALE_AFTER
            and market_open(symbol, now) and market_open(symbol, now - STALE_AFTER))


def bars_dir(data: Path, env: Mapping[str, str] | None = None) -> Path | None:
    """data/bars/<broker>: BROKER from the environment, else the only broker directory there is."""
    env = os.environ if env is None else env
    name = env.get("BROKER", "").strip()
    if name:
        return Path(data) / "bars" / name
    dirs = [p for p in (Path(data) / "bars").glob("*") if p.is_dir()]
    return dirs[0] if len(dirs) == 1 else None


def freshness(root: Path, data: Path, now: datetime | None = None, env: Mapping[str, str] | None = None) -> dict:
    """{symbol: {"until": iso | None, "lag_s": float | None, "stale": bool}} from the cache's coverage files."""
    from ..symbols import active_symbols
    now = (now or datetime.now(UTC)).astimezone(UTC)
    d = bars_dir(data, env)
    out = {}
    for sym in sorted(active_symbols(root) or []):
        try:
            cov = json.loads((d / sym / "M1" / "coverage.json").read_text(encoding="utf-8")) if d else []
        except (OSError, ValueError):
            cov = []
        end = cache_end(cov)
        out[sym] = {"until": end.isoformat(timespec="seconds") if end else None,
                    "lag_s": (now - end).total_seconds() if end else None, "stale": stale(sym, end, now)}
    return out


def check(root: Path, data: Path, now: datetime | None = None, env: Mapping[str, str] | None = None) -> dict:
    """The stale-data check: an alert (data/lab/alerts.jsonl) when a symbol turns stale, another when it is
    current again; the stale set is kept in the top-up state for HEALTH.md and the panel."""
    now = (now or datetime.now(UTC)).astimezone(UTC)
    fr = freshness(root, data, now, env)
    st = read_state(data)
    was = dict(st.get("stale") or {})
    now_stale = {s: (was.get(s) or now.isoformat(timespec="seconds")) for s, f in fr.items() if f["stale"]}
    for s in sorted(set(now_stale) - set(was)):
        f = fr[s]
        _alert(data, "BARS_STALE", f"{s}: the Lab's M1 cache ends {f['until'][:16].replace('T', ' ')} UTC, "
                                   f"{f['lag_s'] / 3600:.1f} h behind on a trading day (the hourly top-up isn't working)")
    for s in sorted(set(was) - set(now_stale)):
        _alert(data, "BARS_CURRENT", f"{s}: the Lab's M1 cache is current again")
    st.update(stale=now_stale, checked_at=now.isoformat(timespec="seconds"))
    _save(data, st)
    return fr


def _alert(data: Path, code: str, message: str) -> None:
    p = Path(data) / "lab" / "alerts.jsonl"
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("a", encoding="utf-8") as f:
        f.write(json.dumps({"time": datetime.now(UTC).isoformat(timespec="seconds"), "code": code, "trader": None,
                            "message": message}) + "\n")
    log.warning("%s: %s", code, message)
