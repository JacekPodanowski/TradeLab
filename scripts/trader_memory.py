"""How much memory the Trader needs for a portfolio (owner, 2026-10-18: "is there a strategy limit the Trader can handle?").

The Trader's memory grows with what it keeps between bars: one engine Track per strategy x symbol x timeframe, and
the live bar buffers (market/feed.py LiveBars), one per symbol x fetched timeframe, as long as the longest warm-up any
track asks of it (H4 and D1 are built from H1, so a 360-day daily channel keeps ~13,000 H1 bars). This script builds
exactly those, as execution/trading.py `load()` and LiveBars do, and measures them with tracemalloc:

    python scripts/trader_memory.py                       # the families trading now (control/portfolio.yaml)
    python scripts/trader_memory.py --add fam_a fam_b     # ... and what these would add
    python scripts/trader_memory.py --all                 # every family not archived (the upper bound)

It prints MB per track and per bar buffer, and the Trader's room under its memory limit: the container's measured
use (results/VPS.md) minus what this script finds for the tracks trading now is the base (Python, the broker client,
the journal), the rest of the limit divided by the average cost of a track is the room. The transient arrays of a
bar's evaluation are not counted (freed after each bar, a few MB at most), so leave ~20% headroom.
"""
from __future__ import annotations

import argparse
import re
import sys
import tracemalloc
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import yaml  # noqa: E402

from tradelab.broker.base import TF_MINUTES, Bar  # noqa: E402
from tradelab.market.feed import BUILT_FROM  # noqa: E402
from tradelab.research.backfill import warmup_plan  # noqa: E402
from tradelab.research.sizing import trading_version  # noqa: E402
from tradelab.strategy import synthetic  # noqa: E402
from tradelab.strategy.engine import Track  # noqa: E402
from tradelab.strategy.orders import entry_orders  # noqa: E402
from tradelab.strategy.spec import load as load_doc, track_doc, tracks as doc_tracks  # noqa: E402
from tradelab.symbols import active_symbols  # noqa: E402

KEEP_EXTRA = 50                                   # LiveBars.keep_extra
MB = 1024 * 1024


def families(port: dict, add: list[str], every: bool) -> list[str]:
    fams = port.get("families") or {}
    archived = set(port.get("archived") or [])
    if every:
        return [f for f in fams if f not in archived]
    return [f for f, e in fams.items() if isinstance(e, dict) and e.get("enabled")] + [f for f in add if f in fams]


def version_file(fam: str, entry: dict | None) -> Path | None:
    vs = sorted(int(m[1]) for p in (ROOT / "strategies" / fam).glob("v*.tsf.yaml") if (m := re.search(r"v(\d+)", p.stem)))
    v = trading_version(entry, vs)
    return ROOT / "strategies" / fam / f"v{v}.tsf.yaml" if v else None


def measure(fams: list[str], port: dict) -> dict:
    active = active_symbols(ROOT)
    tracks, want = [], {}
    tracemalloc.start()
    t0 = tracemalloc.take_snapshot()
    for fam in fams:
        p = version_file(fam, (port.get("families") or {}).get(fam))
        if p is None:
            continue
        doc = load_doc(p)
        for sym, tf in doc_tracks(doc):
            if active is not None and sym not in active:
                continue
            _, digits, point, pip = synthetic.units(sym)
            t = Track(doc, sym, tf, point=point, pip=pip, digits=digits)
            orders = entry_orders(track_doc(doc, sym, tf), t)
            tracks.append((fam, sym, tf, t, orders))
            for k, n in warmup_plan(doc, sym, tf).items():
                if k not in TF_MINUTES:
                    continue
                src = BUILT_FROM.get(k)
                key, count = ((sym, src), (n + 2) * (TF_MINUTES[k] // TF_MINUTES[src])) if src else ((sym, k), n)
                want[key] = max(want.get(key, 0), count)
    t1 = tracemalloc.take_snapshot()
    t_start = datetime(2020, 1, 1, tzinfo=timezone.utc)
    bufs = {key: [Bar(t_start + timedelta(minutes=i * TF_MINUTES[key[1]]), 1.0 + i, 2.0 + i, 0.5 + i, 1.5 + i, 10.0)
                  for i in range(n + KEEP_EXTRA)] for key, n in want.items()}
    t2 = tracemalloc.take_snapshot()
    tracemalloc.stop()
    size = lambda a, b: sum(s.size_diff for s in b.compare_to(a, "filename")) / MB
    return {"tracks": len(tracks), "track_mb": size(t0, t1), "buffers": len(bufs),
            "bars": sum(len(b) for b in bufs.values()), "buffer_mb": size(t1, t2), "want": want, "keep": (tracks, bufs)}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--add", nargs="*", default=[], help="families to add to the ones trading now")
    ap.add_argument("--all", action="store_true", help="every family not archived")
    ap.add_argument("--used-mb", type=float, help="the Trader container's memory use now (results/VPS.md)")
    ap.add_argument("--limit-mb", type=float, default=256, help="its limit (docker-compose.yml trader mem_limit)")
    a = ap.parse_args()
    port = yaml.safe_load((ROOT / "control" / "portfolio.yaml").read_text(encoding="utf-8")) or {}
    now = measure(families(port, [], False), port)
    print(f"trading now: {now['tracks']} tracks {now['track_mb']:.1f} MB, {now['buffers']} bar buffers "
          f"({now['bars']:,} bars) {now['buffer_mb']:.1f} MB")
    if a.add or a.all:
        new = measure(families(port, a.add, a.all), port)
        print(f"with the others: {new['tracks']} tracks {new['track_mb']:.1f} MB, {new['buffers']} bar buffers "
              f"({new['bars']:,} bars) {new['buffer_mb']:.1f} MB")
    else:
        new = now
    per = (now["track_mb"] + now["buffer_mb"]) / max(now["tracks"], 1)
    print(f"average now: {per:.2f} MB a track (its share of the buffers included)")
    if a.used_mb:
        base = a.used_mb - now["track_mb"] - now["buffer_mb"]
        need = base + new["track_mb"] + new["buffer_mb"]
        print(f"base (Python, broker client, journal): ~{base:.0f} MB; this portfolio needs ~{need:.0f} MB "
              f"(+20% headroom: {need * 1.2:.0f} MB) of the {a.limit_mb:.0f} MB limit")
        room = (a.limit_mb / 1.2 - base) / per if per > 0 else float("inf")
        print(f"room at today's average: ~{room:.0f} tracks under {a.limit_mb:.0f} MB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
