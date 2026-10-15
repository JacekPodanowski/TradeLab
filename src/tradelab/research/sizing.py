"""Equal-swing sizing (owner, 2026-10-12; IDEAS.md I-024, docs/superpowers/specs/2026-10-12-swing-score-design.md §3).

Every family should swing the account by about the same amount a day, so one wild family does not decide the
result. Once a month the Lab sets each family's risk multiplier

    w = target_sd_day / the family's 10Y sd_day     (its trading version, all its tracks together)

within MIN_W..MAX_W, moving at most STEP x (up or down) from last month; w = 1 without a 10Y figure or with fewer
than MIN_TRADES trades on it. `target_sd_day` is set once (the median sd_day of the enabled families on the first
run) and then frozen. The result is control/sizing.yaml; the Trader reads it through the bundle and applies it only
while `enabled: true` (execution/risk.py `Sizing`). The owner's T-126 switches it on.

Strategies that lose together (research/risk.py, results/RISK.md) can share one budget: with `cluster_budget: true`
in control/sizing.yaml (the owner's switch, default off) each weight is multiplied by its family's cluster factor
from results/data/risk.csv (the demo book), so a cluster swings like one strategy; still within MIN_W..MAX_W.

The figures come from results/data/backtests.csv: the row of a family's trading version, period 10Y, whole-version
(symbol empty or ALL), with the columns `sd_day` and `n` (research/backfill.py, T-119).
"""
from __future__ import annotations

import csv
import re
import statistics
from datetime import date
from pathlib import Path

import yaml

MIN_W, MAX_W, STEP, MIN_TRADES = 0.25, 3.0, 1.5, 100
FILE = Path("control") / "sizing.yaml"


def trading_version(entry: dict | None, versions: list[int]) -> int | None:
    """The version that trades: the first pin, else the newest not pruned."""
    entry = entry or {}
    pruned = {int(str(v).lstrip("v")) for v in entry.get("prune") or []}
    live = [v for v in versions if v not in pruned]
    for p in entry.get("pin") or []:
        if int(str(p).lstrip("v")) in live:
            return int(str(p).lstrip("v"))
    return max(live) if live else None


def family_sd_day(root: Path) -> dict[str, dict]:
    """{"family@vN": {"sd_day": float, "n": int}} from the 10Y whole-version rows of backtests.csv."""
    p = Path(root) / "results" / "data" / "backtests.csv"
    out: dict[str, dict] = {}
    if not p.exists():
        return out
    with p.open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            if r.get("period") != "10Y" or (r.get("symbol") or "ALL") != "ALL":
                continue
            try:
                out[r["variant"]] = {"sd_day": float(r["sd_day"]), "n": int(float(r["n"]))}
            except (KeyError, TypeError, ValueError):
                continue
    return out


def weight(target: float, sd_day: float | None, n: int, prev: float | None) -> float:
    """One family's multiplier (see the module docstring)."""
    if not sd_day or not sd_day > 0 or n < MIN_TRADES:
        return 1.0
    w = min(MAX_W, max(MIN_W, target / sd_day))
    if prev:
        w = min(prev * STEP, max(prev / STEP, w))
    return round(w, 3)


def _families(root: Path) -> dict[str, int | None]:
    """{family: trading version} of the enabled families."""
    doc = yaml.safe_load((Path(root) / "control" / "portfolio.yaml").read_text(encoding="utf-8")) or {}
    out = {}
    for fam, entry in (doc.get("families") or {}).items():
        if (entry or {}).get("enabled", True) is False:
            continue
        vs = [int(m[1]) for p in (Path(root) / "strategies" / fam).glob("v*.tsf.yaml") if (m := re.match(r"v(\d+)\.", p.name))]
        out[fam] = trading_version(entry, vs)
    return out


def load(root: Path) -> dict:
    try:
        return yaml.safe_load((Path(root) / FILE).read_text(encoding="utf-8")) or {}
    except (OSError, yaml.YAMLError):
        return {}


def update(root: Path, today: date | None = None, force: bool = False) -> dict | None:
    """Recompute control/sizing.yaml once a month (the first run of a month); None = nothing to do."""
    root, today = Path(root), today or date.today()
    cur = load(root)
    if not force and str(cur.get("updated", ""))[:7] == today.isoformat()[:7]:
        return None
    figures, fams = family_sd_day(root), _families(root)
    sds = {f: figures.get(f"{f}@v{v}") for f, v in fams.items() if v is not None}
    target = cur.get("target_sd_day")
    if target is None:                                            # set once, then frozen
        known = [s["sd_day"] for s in sds.values() if s and s["n"] >= MIN_TRADES and s["sd_day"] > 0]
        if not known:
            return None                                           # nothing measured yet: try again later
        target = round(statistics.median(known), 4)
    old = cur.get("weights") or {}
    cluster = {}
    if cur.get("cluster_budget"):
        from .risk import factors
        cluster = factors(root)
    weights, src = {}, {}
    for f, v in fams.items():
        s = sds.get(f)
        weights[f] = weight(target, s and s["sd_day"], s["n"] if s else 0, old.get(f))
        if cluster and f in cluster:
            weights[f] = round(min(MAX_W, max(MIN_W, weights[f] * cluster[f])), 3)
        if s:
            src[f] = {"version": f"v{v}", "sd_day": round(s["sd_day"], 4)}
    doc = {"enabled": bool(cur.get("enabled", False)), "cluster_budget": bool(cur.get("cluster_budget", False)),
           "target_sd_day": target, "weights": weights,
           "updated": today.isoformat(), "from": src}
    (root / FILE).write_text(
        "# Equal-swing sizing (research/sizing.py, monthly). enabled: false = no effect; the owner switches it on (T-126).\n"
        + yaml.safe_dump(doc, sort_keys=False), encoding="utf-8")
    return doc
