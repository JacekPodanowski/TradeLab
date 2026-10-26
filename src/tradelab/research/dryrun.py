"""A harvested draft's dry run before it is imported (owner, 2026-10-09: the first converted chart patterns tested
`close < sr.support`, never true, and a state that stays true for days instead of a one-bar event).

The draft's entry triggers (a strategy) or its detection (a formation) run on the last DAYS of our real bars, on the
first of its symbols and timeframes that has them. Refused, with the reason the agents read in brief/known.md:
- it never fires (a condition that can't be true);
- its trigger fires but its side's `filters` never pass with it (2026-10-25: vwap_mean_reversion was imported with
  a `filters:` list holding a long and a short condition; a list applies to both sides, so every entry was blocked
  and it backfilled 0 trades on 9 tracks). A filter that reads the position (not static) counts as passing here, never a false refusal;
- a formation is a state, not an event: more than MAX_RUN of its true bars follow a true bar (the event study
  needs the bar it happens on). Measured 2026-10-09 on every formation we have: the honest ones 0-0.49 (most
  under 0.2; a once-a-day session window counts as events), the converted head-and-shoulders drafts 0.65-0.66.
No bars on disk, a side built from stages only, or an error here: no verdict, the draft is imported as before (the
backfill or the Formationer says the rest).

    check(doc, kind, cache)   the reason to refuse it, or None
    checker(root, data)       check() bound to the Lab's bar cache, or None when there is none
"""
from __future__ import annotations

import logging
from datetime import datetime, timedelta, timezone
from pathlib import Path

log = logging.getLogger("tradelab.dryrun")
DAYS = 365
WARMUP_DAYS = 30
MAX_RUN = 0.6            # a formation whose true bars mostly follow a true bar is a state, not an event
MIN_BARS = 200           # fewer bars in the year: no verdict


def fires(doc: dict, kind: str, cache, end: datetime | None = None) -> tuple[int, int, float, str, int, str] | None:
    """(bars in the session, bars a trigger is true, the share of those right after a true bar, "SYMBOL TF", bars a
    trigger and every filter of its side are true, the blocking filter "side name" when that is 0, else "") on the
    first track with bars; the side that fires most; None: no verdict."""
    from ..formations import data as bars
    from ..formations.spec import detect_doc
    from ..formations.study import session_mask
    from ..strategy import synthetic
    from ..strategy.engine import Track, _full
    from ..strategy.expr import truth
    from .backfill import warmup_days, warmup_plan

    tsf = detect_doc(doc) if kind == "formation" else doc
    market = doc.get("market") or {}
    end = end or datetime.now(timezone.utc)
    start = end - timedelta(days=DAYS)
    for sym in market.get("symbols") or []:
        for tf in market.get("timeframes") or []:
            plan = warmup_plan(tsf, sym, tf)
            w0 = start - timedelta(days=max(WARMUP_DAYS, warmup_days(plan)))
            try:
                series = bars.series(cache, sym, set(plan) | {tf}, w0, end)
            except (LookupError, OSError, ValueError):
                continue
            main = series.get(tf)
            if main is None or len(main) < MIN_BARS:
                continue
            _, digits, point, pip = synthetic.units(sym)
            track = Track(tsf, sym, tf, point=point, pip=pip, digits=digits)
            track.prepare(series)
            live = session_mask(track) & track._ready & (main.close_time >= start.timestamp())
            n, hits, run, seen, entries, blocker = int(live.sum()), 0, 0.0, False, 0, ""
            for name, side in track.sides.items():
                if side.get("trigger") is None:
                    continue
                seen = True
                trig = (truth(_full(track.env, side["trigger"])) == 1) & live
                h = int(trig.sum())
                if h > hits:
                    hits, run = h, float((trig[1:] & trig[:-1]).sum()) / h
                ok, cut = trig, ""
                for fname, node in track.filters.get(name) or []:
                    if not node.static:
                        continue
                    passed = ok & (truth(_full(track.env, node)) == 1)
                    if ok.any() and not passed.any() and not cut:
                        cut = f"{name} {fname}"
                    ok = passed
                e = int(ok.sum())
                if e > entries:
                    entries = e
                elif not entries and cut and not blocker:
                    blocker = cut
            if not seen or n < MIN_BARS:
                return None
            return n, hits, run, f"{sym} {tf}", entries, "" if entries else blocker
    return None


def check(doc: dict, kind: str, cache, end: datetime | None = None) -> str | None:
    try:
        r = fires(doc, kind, cache, end)
    except Exception as e:                                   # noqa: BLE001  no verdict: the tests say the rest
        log.warning("dry run of %s: %s: %s", doc.get("id") or (doc.get("meta") or {}).get("name"), type(e).__name__, e)
        return None
    if r is None:
        return None
    n, hits, run, where, entries, blocker = r
    if hits == 0:
        return (f"never fires: true on 0 of {n} {where} bars in the last year (a condition that can't be true? "
                "sr_levels' support is always below the close and resistance above: a break is `close < sr.support[1]`)")
    if entries == 0 and blocker:
        side, name = blocker.split(" ", 1)
        return (f"never enters: the trigger is true on {hits} of {n} {where} bars in the last year, but the filter "
                f"`{name}` is false on every one of them for the {side} side (a `filters:` list applies to both sides: "
                "give each side its own, `filters: {long: [...], short: [...]}`, or leave out a filter that repeats "
                "the trigger)")
    if kind == "formation" and run > MAX_RUN:
        return (f"a state, not a one-bar event: {run:.0%} of its {hits} true {where} bars in the last year follow a "
                "true bar (use cross_above / cross_below, or a structure indicator's bos)")
    return None


def checker(root: Path, data: Path | None):
    """check() with the Lab's bar cache, or None when there is no cache (tests, a PC without bars)."""
    if data is None or not (Path(data) / "bars").is_dir():
        return None
    try:
        from ..backtest.run import default_cache
        cache = default_cache(Path(root), Path(data))
    except Exception as e:                                   # noqa: BLE001
        log.warning("dry run: no bar cache: %s", e)
        return None
    return lambda doc, kind: check(doc, kind, cache)
