"""Promote and retire on the live demo results (docs/EVOLUTION.md §4 step 6), once a UTC day.

The analyzer computes, the evolver reads: the live trades come from results/data/trades.csv (every closed
trade, written nightly). A pinned version is never retired or replaced.

    retire   ≥ retirement.min_live_trades and the upper end of the 90% CI of E < 0, or drawdown ≤ max_dd_r
    promote  challenger and champion both ≥ promotion.min_live_trades over the same period (the challenger's
             life), the standard error of the difference resolves min_detectable_r, and the day-cluster
             bootstrap gives P(E_challenger > E_champion) ≥ p_better
"""
from __future__ import annotations

import csv
from pathlib import Path

from . import portfolio as pf
from .stats import difference, p_better, pooled


def live_trades(root: Path) -> dict[str, list[tuple[str, float]]]:
    out: dict[str, list[tuple[str, float]]] = {}
    try:
        with open(Path(root) / "results" / "data" / "trades.csv", encoding="utf-8", newline="") as f:
            for row in csv.DictReader(f):
                try:
                    out.setdefault(row["variant"], []).append((row["t_out"], float(row["r"])))
                except (KeyError, TypeError, ValueError):
                    continue
    except OSError:
        pass
    return {k: sorted(v) for k, v in out.items()}


def lifecycle(ev, st: dict) -> str | None:
    """One check a day: returns a summary when something changed, else None (the search goes on)."""
    today = f"{ev.now:%Y-%m-%d}"
    if st.get("lifecycle_day") == today:
        return None
    st["lifecycle_day"] = today
    cfg = ev.cfg
    ret, pro = cfg.get("retirement") or {}, cfg.get("promotion") or {}
    trades = live_trades(ev.root)
    done = []
    for fam, entry in ev.portfolio().items():
        entry = entry or {}
        vs = ev.versions(fam)
        for v in ev.active(entry, vs):
            if pf.pinned(entry, v):
                continue
            s = pooled(trades.get(f"{fam}@v{v}") or [])
            why = None
            if s["n"] >= int(ret.get("min_live_trades") or 30) and s["ci90_hi"] is not None and s["ci90_hi"] < 0:
                why = f"upper 90% CI {s['ci90_hi']:+.2f}R after {s['n']} trades"
            elif s["n"] and s["max_dd_r"] <= float(ret.get("max_dd_r") or -15):
                why = f"drawdown {s['max_dd_r']:.1f}R"
            if why:
                entry = pf.write(ev.root, fam, "retire", v)
                ev.store.event("RETIRE", fam, ev.now, variant=f"{fam}@v{v}", why=why)
                done.append(f"retired {fam}@v{v}")
        act = ev.active(entry, vs)
        champ = ev.champion(entry, act)
        if champ is None or pf.pinned(entry, champ):
            continue
        best = None
        for v in act:
            if v == champ:
                continue
            new = trades.get(f"{fam}@v{v}") or []
            if not new:
                continue
            old = [t for t in trades.get(f"{fam}@v{champ}") or [] if t[0] >= new[0][0]]    # the same period
            n = int(pro.get("min_live_trades") or 100)
            if len(new) < n or len(old) < n:
                continue
            d = difference(new, old)
            if d["se"] is None or 1.96 * d["se"] > ev.min_r or (d["d"] or 0) <= 0:
                continue
            p = p_better(new, old, int(pro.get("bootstrap_samples") or 5000))
            if p is not None and p >= float(pro.get("p_better") or 0.8) and (best is None or p > best[1]):
                best = (v, p, d["d"])
        if best:
            pf.write(ev.root, fam, "promote", best[0])
            ev.store.event("PROMOTE", fam, ev.now, variant=f"{fam}@v{best[0]}", replaced=f"{fam}@v{champ}",
                           why=f"P(better)={best[1]:.2f}, d {best[2]:+.2f}R")
            done.append(f"promoted {fam}@v{best[0]}")
    return "evolver: " + ", ".join(done) if done else None
