"""Download M1 history from the broker into the Lab's bar cache in bulk (the backfill fetches only what one cell needs).

    docker compose exec research python scripts/history_download.py                  # every active symbol, 2016 on
    docker compose exec research python scripts/history_download.py --symbols EURUSD --log data/logs/history_download.log

One source: our broker's own M1 bars (cTrader), fetched THROUGH THE TRADER (GET /bars): there is one broker token
pair (one per Open API app) and the Trader holds it, so the Lab never logs in to the broker itself (a second login
would renew the pair and log the Trader out; docs/BROKER.md -> Who logs in). Run it inside the research container,
where TRADER_URL resolves. Every symbol in control/symbols.yaml, into data/bars/<broker>/<symbol>/M1/<yyyy-mm>.csv.gz
with coverage.json: exactly where the backfill reads them. Only missing ranges are fetched, so a rerun (or a restart
after a crash) adds the new days and never removes old ones. The broker has M1 from about 2011 (FX), 2012 (gold),
2014 (NAS100) and 2017 (BTCUSD, XTIUSD); we keep from 2016 (owner, 2026-09-29: about 10 years is enough). The 10
years are downloaded already; the research worker's hourly top-up keeps them current, so this is for a new symbol.

Gentle, because the Trader trades on the same broker connection (research/DATA_SOURCES.md): three workers by default;
7 ran without throttling (owner, 2026-10-12), so for new symbols pass --workers = the number of symbols;
(three symbols at once, about 3 requests a second; owner, 2026-10-07: measured without throttling), 5 days per
request, a 1-second pause after each (cTrader allows 5 history requests a second per connection). Run it in its own
container, so a restart of the research service doesn't end it:
    docker compose run -d --rm --no-deps --name tradelab-history-download research python scripts/history_download.py --symbols ...
 When
the broker throttles us, the pause doubles for good and the request waits and retries; the cache is saved after
every month. scripts/history_download_loop.sh restarts it if the process dies. Progress: --status.
"""
from __future__ import annotations

import argparse
import queue
import sys
import threading
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from tradelab.broker.base import Bar                     # noqa: E402
from tradelab.market.bar_cache import BarCache           # noqa: E402
from tradelab.paths import data_dir                      # noqa: E402

UTC = timezone.utc


def trader_source():
    """The Trader's GET /bars, the Lab's only way to the broker. Stops when no Trader is configured."""
    from tradelab.cli import _load_dotenv
    from tradelab.research.worker import make_cache_factory
    _load_dotenv()
    cache = make_cache_factory(ROOT, data_dir())()
    if cache is None:
        raise RuntimeError("no Trader to download through: TRADER_URL / TRADER_TOKEN in .env (run it in the "
                           "research container: docker compose exec research python scripts/history_download.py)")
    return cache.source


class Broker:
    """The broker's M1 bars through the Trader, `days` per request, with a pause after each. cTrader allows 5
    history requests a second per connection, and the Trader trades on that connection: we stay well below and
    slow down by ourselves when it complains."""

    FIRST = {"EURUSD": "2011-02-01", "GBPUSD": "2011-02-01", "USDJPY": "2011-02-01", "XAUUSD": "2012-06-01",
             "NAS100": "2014-07-01", "BTCUSD": "2017-06-01", "XTIUSD": "2017-07-01"}     # measured 2026-09-29

    def __init__(self, pause: float = 1.0, days: int = 5):
        self.src = trader_source()
        self.name, self.pause, self.days = self.src.name, pause, days

    @staticmethod
    def active() -> list[str]:
        import yaml
        return yaml.safe_load((ROOT / "control/symbols.yaml").read_text(encoding="utf-8"))["active"]

    def first(self, symbol) -> datetime:
        return datetime.fromisoformat(self.FIRST.get(symbol, "2011-01-01")).replace(tzinfo=UTC)

    def close(self) -> None:
        pass                                                               # the Trader keeps its connection

    def _chunk(self, symbol, a, b) -> list[Bar]:
        wait = 15
        for _ in range(10):
            try:
                bars = self.src.fetch(symbol, "M1", a, b)
                time.sleep(self.pause)
                return bars
            except Exception as e:                                         # noqa: BLE001
                if "rate limit" in str(e).lower():
                    self.pause = min(self.pause * 2, 5.0)                       # slower from now on
                print(f"  {symbol} {a:%Y-%m-%d}: {type(e).__name__}: {str(e)[:100]} - waiting {wait}s,"
                      f" pause now {self.pause:.1f}s", flush=True)
                time.sleep(wait)
                wait = min(wait * 2, 1800)
        raise RuntimeError(f"{symbol} {a:%Y-%m-%d}: gave up after 10 tries")

    def fetch(self, symbol, tf, start, end) -> list[Bar]:                 # the BarSource interface
        out, t = [], start
        while t < end:
            t2 = min(datetime(t.year, t.month, t.day, tzinfo=UTC) + timedelta(days=self.days), end)
            out += self._chunk(symbol, t, t2)
            t = t2
        return out


def next_month(t: datetime) -> datetime:
    return datetime(t.year + t.month // 12, t.month % 12 + 1, 1, tzinfo=UTC)


def status(start: datetime, log: Path | None) -> None:
    """Months covered per symbol since `start` (from coverage.json), and the pace from the log."""
    import json
    from tradelab.broker.registry import broker_name
    from tradelab.cli import _load_dotenv
    _load_dotenv()
    now = datetime.now(UTC)
    root = data_dir() / "bars" / broker_name()
    total = done = 0
    lines = []
    for sym in Broker.active():
        a = max(start, datetime.fromisoformat(Broker.FIRST.get(sym, "2011-01-01")).replace(tzinfo=UTC))
        need = (now - a).total_seconds()
        try:
            cov = json.loads((root / sym / "M1" / "coverage.json").read_text())
        except (OSError, ValueError):
            cov = []
        have = sum(max(0.0, min(e, now.timestamp()) - max(s, a.timestamp())) for s, e in cov)
        total, done = total + need, done + have
        until = max((e for s, e in cov if s <= a.timestamp() + 86400), default=None)
        lines.append(f"  {sym:7s} {100 * have / need:5.1f}%  from {a:%Y-%m}"
                     + (f", done to {datetime.fromtimestamp(until, UTC):%Y-%m-%d}" if until else ""))
    print(f"history download: {100 * done / total:.1f}% of {total / 86400 / 30.4:.0f} symbol-months")
    print("\n".join(lines))
    if log and log.exists():
        rows = [r for r in log.read_text(encoding="utf-8").splitlines() if r.startswith("  ") and " +" in r]
        print(f"  last: {rows[-1].strip() if rows else '-'}")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--from", dest="start", default="2016-01-01", help="first day (default 2016-01-01)")
    ap.add_argument("--symbols", nargs="*", help="default: every symbol in control/symbols.yaml")
    ap.add_argument("--log", help="also append the progress lines to this file")
    ap.add_argument("--workers", type=int, default=3,
                    help="symbols downloaded at once (default 3, ~3 requests a second, under cTrader's 5; the Trader "
                         "trades on the same connection; 7 workers measured fine on 2026-10-12, so use one per symbol to download)")
    ap.add_argument("--status", action="store_true", help="show the progress and exit")
    ap.add_argument("--source", nargs="*", choices=["broker"], help=argparse.SUPPRESS)     # older loop scripts
    args = ap.parse_args(argv)
    now = datetime.now(UTC)
    start = datetime.fromisoformat(args.start).replace(tzinfo=UTC)
    if args.status:
        status(start, Path(args.log or data_dir() / "logs/history_download.log"))
        return 0
    try:
        trader_source()
    except Exception as e:                                                 # noqa: BLE001
        print(f"history download: {e}", file=sys.stderr)
        return 2
    log = None
    if args.log:
        Path(args.log).parent.mkdir(parents=True, exist_ok=True)
        log = open(args.log, "a", encoding="utf-8", buffering=1)

    def say(line: str) -> None:
        print(line, flush=True)
        if log:
            print(line, file=log)
    say(f"=== {now:%Y-%m-%dT%H:%M:%SZ} from {start:%Y-%m-%d}, {args.workers} workers")
    todo: queue.Queue = queue.Queue()
    for sym in Broker.active():
        if not args.symbols or sym in args.symbols:
            todo.put(sym)
    failed: list[str] = []

    def worker() -> None:
        """One connection per worker; a worker takes the next symbol when it finishes one (own folder, no clashes)."""
        src = Broker()
        cache = BarCache(data_dir() / "bars", src)
        try:
            while True:
                try:
                    sym = todo.get_nowait()
                except queue.Empty:
                    return
                t0, n = time.time(), 0
                m0 = max(start, src.first(sym))
                m0 = datetime(m0.year, m0.month, 1, tzinfo=UTC)
                try:
                    while m0 < now:                                        # one month at a time: saved as it goes
                        for attempt in range(6):
                            try:
                                k = cache.ensure(sym, "M1", max(m0, start), min(next_month(m0), now))
                                break
                            except PermissionError:                        # Windows: a reader (the research
                                if attempt == 5:                           # worker, --status) has the file open
                                    raise
                                time.sleep(2 + 3 * attempt)
                        if k:
                            say(f"  {sym} {m0:%Y-%m} +{k:,d}")
                        n, m0 = n + k, next_month(m0)
                except Exception as e:                                     # noqa: BLE001  the loop script retries
                    say(f"  {sym} stopped at {m0:%Y-%m}: {type(e).__name__}: {str(e)[:120]}")
                    failed.append(sym)
                    continue
                cov = cache.coverage(sym)
                span = (f"{datetime.fromtimestamp(cov[0][0], UTC):%Y-%m-%d} .. "
                        f"{datetime.fromtimestamp(cov[-1][1], UTC):%Y-%m-%d}" if cov else "none")
                say(f"{sym:7s} +{n:>9,d} bars  covered {span}  ({time.time() - t0:.0f}s)")
        finally:
            src.close()

    threads = [threading.Thread(target=worker, name=f"download-{i}") for i in range(max(1, args.workers))]
    for t in threads:
        t.start()
        time.sleep(2)                                                      # stagger the workers
    for t in threads:
        t.join()
    say(f"=== {datetime.now(UTC):%Y-%m-%dT%H:%M:%SZ} " + (f"unfinished: {' '.join(failed)}" if failed else "all done"))
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
