"""The holdout exam (T-20, docs/EVIDENCE.md §2): the gate commit.holdout for one version.

    exam(root, data, row, holdout_cells, backtest=None, cache=None, max_variants=12) -> Verdict

Three questions, the gate's steps in control/evidence.yaml:
    mean   E > 0 on the sealed 6 months (the holdout cells `tradelab research holdout` just ran)
    dsr    the Deflated Sharpe Ratio of the version's trades over the evolver's window before the holdout: does its
           per-trade Sharpe beat what the best of N tries reaches by luck? N = every variant ever tried in the
           family (the ledger's pool evolver:<family>) + the research jobs' sweeps + the version.
    pbo    the Probability of Backtest Overfitting over the same window, by month: the variants of the search that
           made the version (its lineage's search: the parent + every candidate, rebuilt from the registry), or for
           a library version the family's other versions. Fewer than 2 variants: not measurable (noted, passes).
The window's backtests never touch the holdout (backtest.run refuses it).
"""
from __future__ import annotations

from datetime import datetime
from pathlib import Path

from .gates import Sample, Verdict, gate


def _trades(backtest, doc, tracks, a: datetime, b: datetime, cache) -> list[tuple[str, float]]:
    out = []
    for sym, tf in tracks:
        res = backtest(doc, sym, tf, a, b, cache=cache)
        f = res.get("trade_fields") or ["open", "exit", "side", "r"]
        ie, ir = f.index("exit"), f.index("r")
        out += [(row[ie], float(row[ir])) for row in res.get("trade_log") or []]
    return sorted(out)


def monthly(trades: list[tuple[str, float]], months: list[str]) -> list[float]:
    """Mean R per month (0 in a month without trades): the time blocks for PBO."""
    by: dict[str, list[float]] = {}
    for t, r in trades:
        by.setdefault(t[:7], []).append(r)
    return [sum(by[m]) / len(by[m]) if by.get(m) else 0.0 for m in months]


def variants(root: Path, data: Path, family: str, version: int, doc: dict, max_variants: int) -> dict[str, dict]:
    """{label: strategy doc}: the version's own search (parent + every candidate tried), else the family's versions."""
    from ..evolver import variants as V
    from ..evolver.store import Store
    from ..strategy.spec import load
    out = {f"{family}@v{version}": doc}
    lin = (doc.get("meta") or {}).get("lineage") or {}
    search = (lin.get("evidence") or {}).get("search")
    parent = lin.get("parent")
    if search and parent and "@v" in parent:
        p_path = Path(root) / "strategies" / family / f"v{parent.split('@v')[1]}.tsf.yaml"
        if p_path.exists():
            pdoc = load(p_path)
            out[parent] = pdoc
            for r in Store(data).registry(family):
                if r.get("search") == search and r.get("role") in ("candidate", "combo", "screened") and r.get("changes"):
                    out.setdefault(f"{parent}+{V.label(r['changes'])}", V.apply(pdoc, r["changes"]))
                if len(out) >= max_variants:
                    break
            return out
    for p in sorted((Path(root) / "strategies" / family).glob("v*.tsf.yaml")):
        name = f"{family}@{p.name.split('.')[0]}"
        if name not in out and len(out) < max_variants:
            out[name] = load(p)
    return out


def exam(root: Path, data: Path, row: str, holdout_cells: dict, backtest=None, cache=None,
         max_variants: int = 12) -> Verdict:
    from ..evolver.search import Evolver
    from ..strategy.spec import load
    root, data = Path(root), Path(data)
    if backtest is None:
        from ..backtest.run import backtest
    if cache is None and backtest.__module__ == "tradelab.backtest.run":
        from ..backtest.run import default_cache
        cache = default_cache(root, data)
    family, version = row.split("@v")[0], int(row.split("@v")[1])
    doc = load(root / "strategies" / family / f"v{version}.tsf.yaml")
    ev = Evolver(root, data)
    win = ev.window()
    a, b = datetime.fromisoformat(win["start"]), datetime.fromisoformat(win["end"])
    tracks = ev.tracks(doc)
    months = []
    m = a.replace(day=1)
    while m < b:
        months.append(f"{m:%Y-%m}")
        m = m.replace(year=m.year + (m.month == 12), month=m.month % 12 + 1)
    pre = _trades(backtest, doc, tracks, a, b, cache)
    matrix = {row: monthly(pre, months)}
    for name, vdoc in variants(root, data, family, version, doc, max_variants).items():
        if name != row:
            try:
                matrix[name] = monthly(_trades(backtest, vdoc, tracks, a, b, cache), months)
            except Exception:                      # a variant that no longer runs: left out of PBO
                continue
    n = sum(int((c.get("summary") or {}).get("trades") or 0) for c in holdout_cells.values())
    r = sum(float((c.get("summary") or {}).get("r") or 0.0) for c in holdout_cells.values())
    hold = Sample.summary(n, r / n if n else None, None)
    return gate("commit.holdout", root, data).test(hold, family=family, subject=row, pool=f"evolver:{family}",
                                                   pre=Sample.trades(pre), matrix=matrix,
                                                   extra_trials=ev.jobs_tried(family))
