"""Promote and retire on the live demo results (docs/EVOLUTION.md §4 step 6), once a UTC day.

The analyzer computes, the evolver reads: the live trades come from results/data/trades.csv (every closed
trade, written nightly). A pinned version is never retired or replaced.

    retire   the gate commit.retire (control/evidence.yaml): from 30 trades, the always-valid 90% sequence of E
             entirely below 0, or the drawdown limit
    promote  the gate commit.promote: challenger and champion both ≥ 100 trades over the challenger's life, and
             the always-valid 90% sequence of their difference entirely above 0 (docs/EVIDENCE.md §2)
Both are checked every day, which the sequential test allows (a fixed interval checked daily would not). A
version the evolver made (a NEW event) gets its forward outcome in the evidence ledger: good when promoted, bad
when retired or clearly worse than the champion; the calibrator learns from them (docs/EVIDENCE.md §6).
"""
from __future__ import annotations

import csv
from pathlib import Path

from . import portfolio as pf
from ..evidence import Ledger, Sample, gate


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
    trades = live_trades(ev.root)
    retire_g = gate("commit.retire", ev.root, ev.data)
    promote_g = gate("commit.promote", ev.root, ev.data)
    led = Ledger(ev.data)
    made = {e.get("variant") for e in ev.store.events() if e.get("event") == "NEW"}   # tier-2 winners
    judged = {f.get("subject") for f in led.forwards()}

    def forward(name: str, outcome: str, g: str, why: str) -> None:
        if name in made and name not in judged:
            led.forward(name, outcome, g, why)
            judged.add(name)

    done = []
    for fam, entry in ev.portfolio().items():
        entry = entry or {}
        vs = ev.versions(fam)
        for v in ev.active(entry, vs):
            if pf.pinned(entry, v):
                continue
            mine = trades.get(f"{fam}@v{v}") or []
            if not mine:
                continue
            ver = retire_g.test(Sample.trades(mine), family=fam, subject=f"{fam}@v{v}", record=False)
            why = ver.why if ver else None
            if why:
                led.decision({"gate": "commit.retire", "tier": "commit", "result": "pass", "why": why, "family": fam,
                              "subject": f"{fam}@v{v}", "num": ver.num})
                forward(f"{fam}@v{v}", "bad", "commit.retire", why)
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
            ver = promote_g.test(Sample.trades(new, base=Sample.trades(old)), family=fam, subject=f"{fam}@v{v}",
                                 record=False)
            if ver.result == "fail" and ver.num.get("side") == "below":
                forward(f"{fam}@v{v}", "bad", "commit.promote", f"worse than {fam}@v{champ}: {ver.why}")
            if ver and (best is None or ver.num["cs_lo"] > best[1].num["cs_lo"]):
                best = (v, ver)
        if best:
            v, ver = best
            pf.write(ev.root, fam, "promote", v)
            led.decision({"gate": "commit.promote", "tier": "commit", "result": "pass", "why": ver.why, "family": fam,
                          "subject": f"{fam}@v{v}", "num": ver.num})
            forward(f"{fam}@v{v}", "good", "commit.promote", ver.why)
            ev.store.event("PROMOTE", fam, ev.now, variant=f"{fam}@v{v}", replaced=f"{fam}@v{champ}", why=ver.why)
            done.append(f"promoted {fam}@v{v}")
    return "evolver: " + ", ".join(done) if done else None
