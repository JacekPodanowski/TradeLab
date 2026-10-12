"""`tradelab bars pull`: the PC downloads every bar month it is missing from the VPS's cache (docs/VPS.md, the helper).

The same source the PC helper uses for a missing month (remote.RemoteBarSource, the VPS's cache, never the broker),
but for the whole history at once, month by month. A month the VPS does not hold whole is skipped and listed.
"""
from __future__ import annotations

import os
from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime
from pathlib import Path

DEFAULT_SINCE = "2016-01-01"
WORKERS = 12                                                    # months fetched at once (the VPS serves them from disk)


def months(since: datetime, now: datetime):
    y, m = since.year, since.month
    while (y, m) <= (now.year, now.month):
        a = datetime(y, m, 1, tzinfo=UTC)
        b = datetime(y + m // 12, m % 12 + 1, 1, tzinfo=UTC)
        yield a, min(b, now)
        y, m = b.year, b.month


def pull(cache, symbols: list[str], since: datetime, now: datetime | None = None,
         say: Callable[[str], None] = print, workers: int = WORKERS) -> dict[str, dict]:
    """Fill `cache` (a BarCache on a RemoteBarSource) with every missing month of `symbols` from `since`;
    `workers` months at a time, across all symbols."""
    now = (now or datetime.now(UTC)).replace(second=0, microsecond=0)

    def one(sym: str, a: datetime, b: datetime):
        try:
            return sym, a, cache.ensure(sym, "M1", a, b), False
        except LookupError:                                      # the VPS does not hold this month whole
            return sym, a, 0, True

    todo = [(sym, a, b) for sym in symbols for a, b in months(since, now) if cache.missing(sym, "M1", a, b)]
    out = {sym: {"bars": 0, "skipped": []} for sym in symbols}
    with ThreadPoolExecutor(max(1, workers)) as pool:
        for sym, a, n, lacks in pool.map(lambda t: one(*t), todo):
            out[sym]["bars"] += n
            if lacks:
                out[sym]["skipped"].append(f"{a:%Y-%m}")
    for sym, r in out.items():
        sk = r["skipped"]
        say(f"{sym}: {r['bars']} new bars" + (f", {len(sk)} months the VPS lacks ({sk[0]}..{sk[-1]})" if sk else ""))
    return out


def main(symbols: list[str] | None, since: str, root: Path, data: Path, env=None) -> int:
    import yaml

    from ..market.bar_cache import BarCache
    from .remote import Link, LinkError, RemoteBarSource
    env = os.environ if env is None else env
    try:
        link = Link.from_env(env)
    except LinkError as e:
        print(e)
        return 2
    name = (env.get("BROKER") or "").strip() or "broker"
    cache = BarCache(data / "bars", RemoteBarSource(link, name))
    active = yaml.safe_load((root / "control/symbols.yaml").read_text(encoding="utf-8"))["active"]
    chosen = [s for s in active if not symbols or s in symbols]
    if not chosen:
        print("no such symbol in control/symbols.yaml")
        return 2
    try:
        res = pull(cache, chosen, datetime.fromisoformat(since).replace(tzinfo=UTC))
    except LinkError as e:
        print(e)
        return 1
    print(f"done: {sum(r['bars'] for r in res.values())} new bars in data/bars/{name}/")
    return 0
