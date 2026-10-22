"""The spread logger (T-136): IC Markets and Pepperstone EU side by side, measured, not published.

Answers "keep IC Markets, or move to Pepperstone EU?" (TODO.md → For you) from both brokers' own prices:
every minute it reads bid and ask of every symbol both brokers offer (control/symbols.yaml's active list,
mapped in both config/brokers/ profiles) from their live spot streams, and once a day each symbol's swaps.
**Read only: it never places, changes or cancels an order** (it only calls watch_spots, last_quote and
symbol_detail on the adapter).

It never logs in (cTrader gives one token pair per app and a renewal kills the old one: docs/BROKER.md): the
prices come from the Trader's own connections through GET /quotes (node/quotes.py), which is OFF until
`tradelab spreads on` and costs nothing when `tradelab spreads off`. `run_logger` polls it every minute. The
older own-pair route (`open_logger_broker`, SPREADS_CTRADER_*, a second Open API app) stays for a machine
that has such a pair; swaps are read on that route only.

Files: data/brokers/spreads/<UTC date>.csv (every sample: time, broker, symbol, bid, ask, spread, age_s)
and swaps.csv (one row per broker, symbol and day) on the machine that runs it; every hour the summary
results/brokers/spreads.csv (broker, symbol, New York hour: samples, median and 90th-percentile spread in
price units, days, swaps) and results/brokers/SPREADS.md (both brokers against config/costs.yaml).
Hours are New York time: the brokers' rollover is 17:00 New York, and the switch to winter time
(2026-10-25 in Europe, 11-01 in New York) would smear it over two UTC hours.

    tradelab spreads log [--minutes N]      # the logger (24/7 on the VPS; N samples, then stop)
    tradelab spreads summary [--days 14]    # rewrite the summary from the samples now
"""
from __future__ import annotations

import asyncio
import csv
import logging
import os
import statistics
import time
from dataclasses import replace
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Mapping
from zoneinfo import ZoneInfo

import yaml

from ..paths import data_dir as default_data_dir, repo_root
from .base import NotConfigured
from .profiles import CRED_KEYS, Credentials, load_profile

log = logging.getLogger(__name__)
UTC = timezone.utc
NY = ZoneInfo("America/New_York")
BROKERS = ("icmarkets", "pepperstone")
EVERY_S = 60                    # one sample a minute
MAX_AGE_S = 300                 # a quote unchanged this long is a closed market: not a spread the summary counts
KEEP_AGE_S = 3600               # older than this isn't even written (weekends)
SUMMARY_EVERY = 60              # samples between two summaries (an hour)
RETRY_S = 300                   # a broker that failed to connect is tried again after this
ROLLOVER_NY = (17, 18)          # the hours costs.yaml's `spread_by_hour` raises; the good-hours median leaves them out
SWAP_UNITS = {0: "pips", 1: "percent", 2: "points"}     # ProtoOASwapCalculationType
SAMPLE_COLS = ("time", "broker", "symbol", "bid", "ask", "spread", "age_s")
SWAP_COLS = ("date", "broker", "symbol", "swap_long", "swap_short", "unit", "triple_day")
SUMMARY_COLS = ("broker", "symbol", "hour_ny", "samples", "median", "p90", "days", "swap_long", "swap_short", "swap_unit")


def store_dir(data: Path | None = None) -> Path:
    return Path(data or default_data_dir()) / "brokers" / "spreads"


def common_symbols(root: Path | None = None, brokers=BROKERS) -> list[str]:
    """The active symbols every one of these brokers maps (and doesn't mark unavailable), in symbols.yaml order."""
    root = root or repo_root()
    docs = [yaml.safe_load((root / "config" / "brokers" / f"{b}.yaml").read_text(encoding="utf-8")) or {} for b in brokers]
    sym_file = root / "control" / "symbols.yaml"
    if sym_file.exists():
        active = (yaml.safe_load(sym_file.read_text(encoding="utf-8")) or {}).get("active") or []
    else:                                   # the Trader's image has config/ but not control/: the first broker's own list
        active = list((docs[0].get("symbols") or {}) if docs else [])
    return [s for s in active if all(s in (d.get("symbols") or {}) and s not in (d.get("unavailable") or {}) for d in docs)]


def logger_credentials(prefix: str, env: Mapping[str, str]) -> Credentials:
    """The logger's own pair: SPREADS_<PREFIX>_CTRADER_* first, then SPREADS_CTRADER_*; never the Trader's."""
    for source in (f"SPREADS_{prefix}_CTRADER", "SPREADS_CTRADER"):
        got = {k: env.get(f"{source}_{k}", "").strip() for k in CRED_KEYS}
        if any(got.values()):
            creds = Credentials(*(got[k] for k in CRED_KEYS), source=source)
            break
    else:
        raise NotConfigured("the spread logger needs its own token pair: SPREADS_CTRADER_CLIENT_ID, _CLIENT_SECRET, "
                            "_ACCESS_TOKEN, _REFRESH_TOKEN in .env (a second Open API app; docs/BROKER.md)")
    if not creds.complete:
        raise NotConfigured(f"fill in .env: every {creds.source}_* of {', '.join(CRED_KEYS)}")
    trader = {env.get(f"{p}_REFRESH_TOKEN", "").strip() for p in ("CTRADER", f"{prefix}_CTRADER")} - {""}
    if creds.refresh_token in trader:
        raise NotConfigured(f"{creds.source}_REFRESH_TOKEN is the Trader's own: its refresh would log the Trader out; "
                            "authorise the logger's own Open API app")
    return creds


def open_logger_broker(name: str, root: Path | None = None, env: Mapping[str, str] | None = None,
                       data: Path | None = None, url: str | None = None):
    """A not-yet-connected cTrader broker on the logger's own token pair."""
    from .ctrader.adapter import CTraderBroker
    env = os.environ if env is None else env
    profile = load_profile(name, root, env)
    profile = replace(profile, credentials=logger_credentials(profile.env_prefix, env)).require()
    if profile.platform != "ctrader":
        raise NotConfigured(f"{name}: the spread logger reads cTrader spot streams only")
    return CTraderBroker(profile, data or default_data_dir(), url=url)


def _swap_row(day: str, broker: str, symbol: str, d: dict) -> dict:
    """Swaps as the broker states them, pips and points turned into price units (like config/costs.yaml)."""
    unit = SWAP_UNITS.get(int(d.get("swapCalculationType", 0) or 0), "raw")
    scale = {"pips": 10 ** -int(d.get("pipPosition", 0) or 0), "points": 10 ** -int(d.get("digits", 0) or 0)}.get(unit)
    long_, short = float(d.get("swapLong", 0) or 0), float(d.get("swapShort", 0) or 0)
    if scale is not None:
        long_, short, unit = long_ * scale, short * scale, "price"
    return {"date": day, "broker": broker, "symbol": symbol, "swap_long": f"{long_:.10g}", "swap_short": f"{short:.10g}",
            "unit": unit, "triple_day": d.get("swapRollover3Days", "")}


def _append(path: Path, cols, rows: list[dict]) -> None:
    if not rows:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    new = not path.exists()
    with path.open("a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        if new:
            w.writeheader()
        w.writerows(rows)


class SpreadLogger:
    """Both brokers' spot streams, sampled every minute; one broker down never stops the other."""

    def __init__(self, brokers: dict, symbols: list[str], data: Path | None = None, root: Path | None = None,
                 clock=time.time):
        self.brokers = brokers                      # name -> CTraderBroker (not connected yet)
        self.symbols = symbols
        self.dir = store_dir(data)
        self.root = root or repo_root()
        self.clock = clock
        self.watching: dict[str, object] = {}       # name -> the client its subscriptions were made on
        self.unwatched: dict[str, dict[str, str]] = {}      # name -> {symbol: why}
        self.errors: dict[str, str] = {}            # name -> the last connection error
        self.retry_at: dict[str, float] = {}
        self.swaps_day: dict[str, str] = {}         # name -> the UTC day its swaps were last read

    async def _ensure(self, name: str, b) -> bool:
        """Connected and subscribed; after a reconnect (a new client) subscribed again."""
        if b.client is not None and b.client.connected and self.watching.get(name) is b.client:
            return True
        if self.clock() < self.retry_at.get(name, 0):
            return False
        try:
            if b.client is None or not b.client.connected:
                await b.close()
                await b.connect()
            self.unwatched[name] = await b.watch_spots(self.symbols)
            self.watching[name] = b.client
            self.errors.pop(name, None)
            return True
        except Exception as e:                      # noqa: BLE001 - a broker down is logged, the other goes on
            self.errors[name] = f"{type(e).__name__}: {e}"
            self.retry_at[name] = self.clock() + RETRY_S
            log.warning("spreads: %s not connected: %s", name, self.errors[name])
            return False

    async def _swaps(self, name: str, b, day: str) -> None:
        if self.swaps_day.get(name) == day:
            return
        rows = []
        for s in self.symbols:
            if s in self.unwatched.get(name, {}):
                continue
            try:
                rows.append(_swap_row(day, name, s, await b.symbol_detail(s, fresh=True)))
            except Exception as e:                  # noqa: BLE001
                log.warning("spreads: %s %s swaps: %s", name, s, e)
        _append(self.dir / "swaps.csv", SWAP_COLS, rows)
        self.swaps_day[name] = day

    async def sample(self) -> list[dict]:
        """One minute's sample of every watched symbol at every reachable broker, appended to today's file."""
        now = self.clock()
        stamp = datetime.fromtimestamp(now, UTC)
        rows = []
        for name, b in self.brokers.items():
            if not await self._ensure(name, b):
                continue
            await self._swaps(name, b, stamp.date().isoformat())
            for s in self.symbols:
                q = b.last_quote(s)
                if q is None:
                    continue
                age = max(0.0, now - q.time.timestamp())
                if age > KEEP_AGE_S:
                    continue
                rows.append({"time": stamp.strftime("%Y-%m-%dT%H:%M:%SZ"), "broker": name, "symbol": s,
                             "bid": f"{q.bid:.10g}", "ask": f"{q.ask:.10g}", "spread": f"{q.spread:.10g}",
                             "age_s": f"{age:.0f}"})
        _append(self.dir / f"{stamp.date().isoformat()}.csv", SAMPLE_COLS, rows)
        return rows

    async def run(self, minutes: int | None = None, results: Path | None = None, days: int = 14) -> int:
        """Sample every minute (on the minute), the summary every hour and at the end; `minutes` samples, or forever."""
        n = 0
        try:
            while minutes is None or n < minutes:
                await self.sample()
                n += 1
                if n % SUMMARY_EVERY == 0:
                    write_summary(self.dir, results, self.root, days, self.status())
                if minutes is None or n < minutes:
                    await asyncio.sleep(EVERY_S - self.clock() % EVERY_S)
        finally:
            write_summary(self.dir, results, self.root, days, self.status())
            for b in self.brokers.values():
                await b.close()
        return n

    def status(self) -> dict[str, str]:
        """One line a broker for SPREADS.md: connected, or why not; the symbols it can't watch."""
        out = {}
        for name in self.brokers:
            line = f"NOT connected: {self.errors[name]}" if name in self.errors else "connected"
            if bad := self.unwatched.get(name):
                line += "; not watched: " + "; ".join(f"{s} ({why})" for s, why in sorted(bad.items()))
            out[name] = line
        return out


# ---------------- the summary ----------------
def _p90(xs: list[float]) -> float:
    xs = sorted(xs)
    return xs[min(len(xs) - 1, int(0.9 * len(xs)))]


def read_samples(folder: Path, days: int = 14, today: date | None = None) -> list[dict]:
    """The samples of the last `days` UTC days that count: a quote at most MAX_AGE_S old."""
    today = today or datetime.now(UTC).date()
    out = []
    for d in range(days):
        p = folder / f"{(today - timedelta(days=d)).isoformat()}.csv"
        if not p.exists():
            continue
        with p.open(newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                try:
                    if float(r["age_s"]) <= MAX_AGE_S:
                        out.append({"time": r["time"], "broker": r["broker"], "symbol": r["symbol"],
                                    "spread": float(r["spread"])})
                except (KeyError, TypeError, ValueError):
                    continue                    # a line cut by a crash
    return out


def latest_swaps(folder: Path) -> dict[tuple[str, str], dict]:
    p = folder / "swaps.csv"
    out = {}
    if p.exists():
        with p.open(newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                out[(r["broker"], r["symbol"])] = r          # the file is in time order: the last one wins
    return out


def summarize(samples: list[dict], swaps: dict | None = None) -> list[dict]:
    """Per broker, symbol and New York hour (and `all`): samples, median and p90 spread, days with samples."""
    swaps = swaps or {}
    groups: dict[tuple, list[float]] = {}
    days: dict[tuple, set] = {}
    for r in samples:
        t = datetime.strptime(r["time"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=UTC)
        key = (r["broker"], r["symbol"])
        days.setdefault(key, set()).add(t.date())
        for hour in (t.astimezone(NY).hour, "all"):
            groups.setdefault((*key, hour), []).append(r["spread"])
    rows = []
    for (broker, symbol, hour), xs in sorted(groups.items(), key=lambda kv: (kv[0][0], kv[0][1], str(kv[0][2]).zfill(3))):
        sw = swaps.get((broker, symbol), {})
        rows.append({"broker": broker, "symbol": symbol, "hour_ny": hour, "samples": len(xs),
                     "median": f"{statistics.median(xs):.10g}", "p90": f"{_p90(xs):.10g}",
                     "days": len(days[(broker, symbol)]), "swap_long": sw.get("swap_long", ""),
                     "swap_short": sw.get("swap_short", ""), "swap_unit": sw.get("unit", "")})
    return rows


def compare(samples: list[dict], costs: dict, brokers=BROKERS) -> list[dict]:
    """Per symbol and broker: the median outside the rollover hours (what costs.yaml's `spread` means), its p90,
    the median of every hour, days, and the good-hours median ÷ costs.yaml's spread."""
    good: dict[tuple, list[float]] = {}
    every: dict[tuple, list[float]] = {}
    days: dict[tuple, set] = {}
    for r in samples:
        t = datetime.strptime(r["time"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=UTC)
        key = (r["symbol"], r["broker"])
        every.setdefault(key, []).append(r["spread"])
        days.setdefault(key, set()).add(t.date())
        if t.astimezone(NY).hour not in ROLLOVER_NY:
            good.setdefault(key, []).append(r["spread"])
    out = []
    for symbol in sorted({k[0] for k in every}):
        row = {"symbol": symbol, "costs": costs[symbol].spread if symbol in costs else None}
        for b in brokers:
            xs, gs = every.get((symbol, b)), good.get((symbol, b))
            row[b] = None if not xs else {
                "good": statistics.median(gs) if gs else None, "p90": _p90(gs) if gs else None,
                "all": statistics.median(xs), "days": len(days[(symbol, b)])}
        out.append(row)
    return out


def _f(x) -> str:
    return "-" if x is None else f"{x:.5g}"


def render(rows: list[dict], status: dict[str, str] | None, days: int, now: datetime, brokers=BROKERS) -> str:
    lines = [f"# SPREADS · IC Markets and Pepperstone EU, measured · {now:%Y-%m-%d %H:%M} UTC",
             f"read: the last {days} days of the spread logger (T-136, src/tradelab/broker/spreads.py), one sample a minute "
             f"from each broker's live prices, a quote older than {MAX_AGE_S // 60} min (a closed market) left out. "
             "Spreads in price units, like config/costs.yaml; `good` = the median outside 17:00-18:59 New York (the "
             "rollover, what costs.yaml's `spread` means), `p90` its 90th percentile, `all` = every hour, `days` = UTC "
             "days with samples, `×costs` = good ÷ costs.yaml. Commission is not in a quote: compare it on the deals. "
             "Every hour: results/brokers/spreads.csv.", ""]
    if status:
        lines += ["## Brokers", *[f"- {b}: {s}" for b, s in status.items()], ""]
    head = ["symbol", "costs.yaml"]
    for b in brokers:
        head += [f"{b} good", "p90", "all", "days", "×costs"]
    lines += ["## By symbol", "| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    for r in rows:
        cells = [r["symbol"], _f(r["costs"])]
        for b in brokers:
            m = r.get(b)
            if m is None:
                cells += ["-"] * 5
                continue
            ratio = m["good"] / r["costs"] if m["good"] is not None and r["costs"] else None
            cells += [_f(m["good"]), _f(m["p90"]), _f(m["all"]), str(m["days"]), "-" if ratio is None else f"{ratio:.2f}"]
        lines.append("| " + " | ".join(cells) + " |")
    if not rows:
        lines.append("| (no samples yet) |" + " |" * (len(head) - 1))
    return "\n".join(lines) + "\n"


def write_summary(folder: Path, results: Path | None = None, root: Path | None = None, days: int = 14,
                  status: dict[str, str] | None = None, now: datetime | None = None) -> Path:
    """results/brokers/spreads.csv and SPREADS.md from the samples on disk."""
    from ..execution.costs import load_costs
    root = root or repo_root()
    now = now or datetime.now(UTC)
    out = Path(results or root / "results" / "brokers")
    out.mkdir(parents=True, exist_ok=True)
    samples = read_samples(folder, days, now.date())
    tmp = out / "spreads.csv.tmp"
    with tmp.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=SUMMARY_COLS)
        w.writeheader()
        w.writerows(summarize(samples, latest_swaps(folder)))
    os.replace(tmp, out / "spreads.csv")
    (out / "SPREADS.md").write_text(render(compare(samples, load_costs(root)), status, days, now), encoding="utf-8")
    return out / "spreads.csv"


def run_logger(minutes: int | None = None, root: Path | None = None, env: Mapping[str, str] | None = None,
               data: Path | None = None, results: Path | None = None, url: str | None = None) -> int:
    """`tradelab spreads log`: both brokers on the logger's own pair, every common symbol."""
    root = root or repo_root()
    brokers = {b: open_logger_broker(b, root, env, data, url) for b in BROKERS}
    logger = SpreadLogger(brokers, common_symbols(root), data, root)
    return asyncio.run(logger.run(minutes, results))


# ---------------- through the Trader ----------------
class _FeedClient:
    def __init__(self, feed): self.feed = feed
    @property
    def connected(self) -> bool: return self.feed.ok


class FeedBroker:
    """One broker's view of the Trader's /quotes answer, with the few adapter calls SpreadLogger makes."""

    def __init__(self, feed, name: str):
        self.feed, self.name = feed, name
        self.client = _FeedClient(feed)

    async def close(self) -> None: pass

    async def connect(self) -> None:
        await self.feed.refresh()
        if not self.feed.ok:
            raise NotConfigured(self.feed.error)

    async def watch_spots(self, logicals) -> dict[str, str]:
        return dict(((self.feed.snap.get("brokers") or {}).get(self.name) or {}).get("not_watched") or {})

    def last_quote(self, logical: str):
        q = (((self.feed.snap.get("brokers") or {}).get(self.name) or {}).get("quotes") or {}).get(logical)
        if not q:
            return None
        from .base import Quote
        return Quote(logical, q["bid"], q["ask"], datetime.fromtimestamp(self.feed.snap["at"] - q["age_s"], UTC))

    async def symbol_detail(self, logical: str, fresh: bool = False) -> dict:
        raise NotConfigured("swaps are not served by the Trader")


class TraderFeed:
    """GET /quotes of the Trader (TRADER_URL, TRADER_TOKEN); `client` is anything with `_json(method, path, body)`."""

    def __init__(self, client):
        self.client, self.snap, self.ok, self.error = client, {}, False, "not asked yet"

    async def refresh(self) -> None:
        try:
            self.snap = await asyncio.to_thread(self.client._json, "GET", "/quotes")
        except Exception as e:                      # noqa: BLE001 - the Trader unreachable is a status line
            self.ok, self.error = False, f"the Trader: {e}"
            return
        self.ok = bool(self.snap.get("on"))
        self.error = "" if self.ok else "quotes are switched off on the Trader (tradelab spreads on)"


class TraderSpreadLogger(SpreadLogger):
    async def sample(self) -> list[dict]:
        await self.brokers[BROKERS[0]].feed.refresh()
        return await super().sample()

    async def _swaps(self, name: str, b, day: str) -> None:
        return None


def trader_client(env: Mapping[str, str] | None = None):
    from ..sync.lab import Lab
    return Lab(env=os.environ if env is None else env).client("primary")


def switch(on: bool, env: Mapping[str, str] | None = None, client=None) -> dict:
    """`tradelab spreads on|off`: the Trader's quote switch (saved there, no restart)."""
    return (client or trader_client(env))._json("POST", "/quotes", {"on": on})


def run_via_trader(minutes: int | None = None, root: Path | None = None, data: Path | None = None,
                   results: Path | None = None, client=None, env: Mapping[str, str] | None = None) -> int:
    root = root or repo_root()
    feed = TraderFeed(client or trader_client(env))
    logger = TraderSpreadLogger({b: FeedBroker(feed, b) for b in BROKERS}, common_symbols(root), data, root)
    return asyncio.run(logger.run(minutes, results))


class AutoCollector:
    """The Trader's quote switch is the only on/off: lab-sync calls `tick()` every minute; switched on, it samples the
    Trader's /quotes into data/brokers/spreads/ and rewrites the summary every hour (and once when it goes off), off or
    unreachable, it costs one GET and writes nothing. No service of its own."""

    def __init__(self, data: Path | None = None, results: Path | None = None, root: Path | None = None,
                 client=None, env: Mapping[str, str] | None = None):
        self.data, self.results, self.root = data, results, root or repo_root()
        self.client, self.env = client, env
        self.feed: TraderFeed | None = None
        self.logger: TraderSpreadLogger | None = None
        self.collecting = False
        self.samples = 0

    def _setup(self) -> None:
        if self.feed is None:
            self.feed = TraderFeed(self.client or trader_client(self.env))
            self.logger = TraderSpreadLogger({b: FeedBroker(self.feed, b) for b in BROKERS},
                                             common_symbols(self.root), self.data, self.root)

    def tick(self) -> int:
        """Rows written this minute (0 while off)."""
        self._setup()
        asyncio.run(self.feed.refresh())
        if not self.feed.ok:
            if self.collecting:                        # it was switched off: the summary of what was collected
                self.collecting = False
                write_summary(self.logger.dir, self.results, self.root, status=self.logger.status())
            self.logger.retry_at.clear()               # switched on again: connect at once, not after RETRY_S
            return 0
        self.collecting = True
        rows = asyncio.run(self.logger.sample())
        self.samples += 1
        if self.samples % SUMMARY_EVERY == 0:
            write_summary(self.logger.dir, self.results, self.root, status=self.logger.status())
        return len(rows)
