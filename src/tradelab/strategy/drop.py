"""A version may drop a track its own history proves bad (the Inventor's market drop, owner-approved 2026-10-15).

The change is `market.avoid` (the engine skips those tracks, strategy/spec.py), listed in `lineage.changes` as
{path: market.avoid, from: [...], to: [...]}. `validate` accepts it only when the parent's backfill rows
(results/data/backtests.csv) show the track below 0 on 3Y, 5Y and 10Y: each with at least MIN_TRADES trades and the
90% interval wholly below 0 after costs. The drop is the version's only change, and no ledger row is removed: the
track's cells stay as trials. The switch between versions is still the swing-score rule (research/candidates.py);
this module only says what a version may drop.
"""
from __future__ import annotations

import csv
from pathlib import Path

PERIODS = ("3Y", "5Y", "10Y")
MIN_TRADES = 100
EVIDENCE = Path("results") / "data" / "backtests.csv"


def tracks(market: dict | None) -> list[str]:
    """market.avoid as "SYMBOL@TF" strings."""
    return [str(t) for t in (market or {}).get("avoid") or []]


def added(doc: dict, parent_doc: dict) -> list[str]:
    """The tracks the version drops that its parent still trades."""
    old = set(tracks(parent_doc.get("market")))
    return [t for t in tracks(doc.get("market")) if t not in old]


def evidence(root) -> dict[tuple[str, str, str], dict]:
    """The backfill rows: (variant, "SYMBOL@TF", period) → the csv row. Empty if the file is missing."""
    rows: dict[tuple[str, str, str], dict] = {}
    try:
        with (Path(root) / EVIDENCE).open(encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f):
                rows[(r["variant"], f"{r['symbol']}@{r['tf']}", r["period"])] = r
    except (OSError, KeyError):
        pass
    return rows


def judge(rows: dict, variant: str, track: str) -> list[str]:
    """Why the track is not proven bad on `variant`; an empty list means it is."""
    why = []
    for per in PERIODS:
        r = rows.get((variant, track, per))
        if r is None:
            why.append(f"{per}: no backfill row yet")
            continue
        try:
            n, hi = int(float(r["n"])), float(r["ci_hi"])
        except (TypeError, ValueError):
            why.append(f"{per}: no interval")
            continue
        if n < MIN_TRADES:
            why.append(f"{per}: {n} trades (under {MIN_TRADES})")
        elif not hi < 0:
            why.append(f"{per}: the 90% interval reaches {hi:+.3f}R")
    return why
