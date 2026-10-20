"""Equal-swing sizing (owner, 2026-10-12; IDEAS.md I-024, docs/superpowers/specs/2026-10-12-swing-score-design.md §3).

Every family should swing the account by about the same amount a day, so one wild family does not decide the
result. Once a month the Lab sets each family's risk multiplier

    w = target_sd_day / the family's 10Y sd_day     (its trading version, all its tracks together)

within MIN_W..MAX_W, moving at most STEP x (up or down) from last month; w = 1 without a 10Y figure or with fewer
than MIN_TRADES trades on it. `target_sd_day` is set once (the median sd_day of the enabled families on the first
run) and then frozen. The result is control/sizing.yaml; the Trader reads it through the bundle and applies it only
while `enabled: true` (execution/risk.py `Sizing`).

Who switches it (owner, 2026-10-15: "the demo account is yours to manage, do it the best way you can"): `mode: auto`
(the default) follows the risk book's verdict for the demo (research/risk.py, results/data/risk.csv): `equal_swing`
→ enabled; `cluster` → enabled with `cluster_budget` (each weight × its family's cluster factor, so strategies that lose
together swing like one); `hrp` → enabled with the risk book's hierarchical-risk-parity weights of the demo book (PLAN.md
direction 11 part 4, the Book's allocation: each cluster that loses together capped at one strategy's swing; used only
when the risk book has a weight for every measured family's trading version, else equal swing until it has); no
verdict (equal R is as good at the same swing, or no risk book yet) → off, every family at 1. The verdict is out of
sample: the weights are fitted on the first half of 10Y and judged on the second. In auto mode the measured weights
are scaled to a mean of 1 (a family without a 10Y figure stays at 1), so sizing moves risk between families and never
adds to the total; the monthly step then applies to the scaled weight (same version only). The file is recomputed on the first run of a month, whenever the verdict's switches change, and whenever a
family's trading version or its first 10Y figure changes. `mode: manual` keeps the file's own `enabled` and `scheme`
(equal_swing, cluster or hrp; an older file's `cluster_budget: true` = cluster). Demo only: real money is the owner's
(CLAUDE.md).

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
SIZING_V = 4                      # + 1 when the method changes: the file is redone at once, not next month
                                  # (3: auto mode steps the scaled weight; a new version or 10Y figure redoes it, T-126;
                                  # 4: the `scheme` key, hrp from the risk book)
SCHEMES = ("equal_swing", "cluster", "hrp")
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


def switches(root: Path, cur: dict) -> tuple[bool, str, str]:
    """(enabled, scheme, why): `mode: auto` from the risk book's demo verdict, `manual` from the file."""
    if cur.get("mode", "auto") == "manual":
        sc = cur.get("scheme") or ("cluster" if cur.get("cluster_budget") else "equal_swing")
        return bool(cur.get("enabled", False)), sc if sc in SCHEMES else "equal_swing", "manual"
    from .risk import demo_verdict
    v = demo_verdict(root)
    if v is None:
        return False, "equal_swing", "auto: no risk book yet (results/data/risk.csv)"
    on = v in SCHEMES
    return on, v if on else "equal_swing", f"auto: the risk book's demo verdict is {v or 'equal R'}"


def update(root: Path, today: date | None = None, force: bool = False) -> dict | None:
    """Recompute control/sizing.yaml on the first run of a month, or when the switches change; None = nothing to do."""
    root, today = Path(root), today or date.today()
    cur = load(root)
    enabled, scheme, why = switches(root, cur)
    figures, fams = family_sd_day(root), _families(root)
    sds = {f: figures.get(f"{f}@v{v}") for f, v in fams.items() if v is not None}
    hrp = {}
    if scheme == "hrp":                                           # the risk book's weights, for these very versions
        from .risk import scheme_weights
        book = scheme_weights(root, "hrp")
        need = [f for f, s in sds.items() if s and s["n"] >= MIN_TRADES and s["sd_day"] > 0]
        missing = [f"{f}@v{fams[f]}" for f in need if not book.get(f"{f}@v{fams[f]}", 0) > 0]
        if missing or not need:
            scheme, why = "equal_swing", why + f"; equal swing until the risk book weighs {', '.join(missing) or 'them'}"
        else:
            hrp = {f: book[f"{f}@v{fams[f]}"] for f in need}
    cluster_on = scheme == "cluster"
    same = (bool(cur.get("enabled", False)), cur.get("scheme") or ("cluster" if cur.get("cluster_budget") else
                                                                   "equal_swing")) == (enabled, scheme)
    # a new trading version or a family's first 10Y figure redoes the file at once (T-126: v9 of a demo family
    # traded at weight 1 for a month because its 10Y row landed a day after the monthly run)
    measured_now = {f: f"v{fams[f]}" for f, s in sds.items() if s}
    measured_was = {f: str((x or {}).get("version")) for f, x in (cur.get("from") or {}).items()}
    if (not force and same and measured_now == measured_was and cur.get("v") == SIZING_V
            and str(cur.get("updated", ""))[:7] == today.isoformat()[:7]):
        return None
    target = cur.get("target_sd_day")
    if target is None:                                            # set once, then frozen
        known = [s["sd_day"] for s in sds.values() if s and s["n"] >= MIN_TRADES and s["sd_day"] > 0]
        if not known:
            return None                                           # nothing measured yet: try again later
        target = round(statistics.median(known), 4)
    old = cur.get("weights") or {}
    cluster = {}
    if cluster_on:
        from .risk import factors
        cluster = factors(root)
    auto = cur.get("mode", "auto") != "manual"
    weights, src = {}, {}
    for f, v in fams.items():
        s = sds.get(f)
        # auto mode: the monthly step is taken on the scaled weight below, not on the raw target / sd_day (T-126:
        # a raw 0.88 against last month's scaled 0.484 was clipped to 0.726 before the scaling)
        weights[f] = weight(target, s and s["sd_day"], s["n"] if s else 0, None if auto else old.get(f))
        if f in hrp:                                              # its share of the book; the scaling below sets the
            weights[f] = hrp[f]                                   # mean to 1 (auto) and the limits
            if not auto:
                m = sum(hrp.values()) / len(hrp)
                weights[f] = round(min(MAX_W, max(MIN_W, hrp[f] / m)), 3)
                if old.get(f):
                    weights[f] = round(min(old[f] * STEP, max(old[f] / STEP, weights[f])), 3)
        if cluster and f in cluster:
            weights[f] = round(min(MAX_W, max(MIN_W, weights[f] * cluster[f])), 3)
        if s:
            src[f] = {"version": f"v{v}", "sd_day": round(s["sd_day"], 4)}
    measured = [f for f in weights if f in src and src[f]["sd_day"] > 0 and (sds.get(f) or {}).get("n", 0) >= MIN_TRADES]
    if auto and measured:                                         # move risk between the measured families, never add
        m = sum(weights[f] for f in measured) / len(measured)     # to it; one without a 10Y figure stays at 1
        for f in measured:
            w = min(MAX_W, max(MIN_W, weights[f] / m))
            prev = old.get(f)
            if prev and src[f]["version"] == measured_was.get(f):  # the monthly step, for the same version only
                w = min(prev * STEP, max(prev / STEP, w))
            weights[f] = round(w, 3)
    doc = {"v": SIZING_V, "mode": "auto" if auto else "manual", "enabled": enabled, "scheme": scheme,
           "cluster_budget": cluster_on, "why": why,
           "target_sd_day": target, "weights": weights, "updated": today.isoformat(), "from": src}
    (root / FILE).write_text(
        "# The demo's sizing (research/sizing.py). mode: auto = the risk book's demo verdict switches it (results/RISK.md);\n"
        "# manual = enabled / scheme (equal_swing, cluster, hrp) as written. enabled: false = every family at 1.\n"
        + yaml.safe_dump(doc, sort_keys=False), encoding="utf-8")
    return doc
