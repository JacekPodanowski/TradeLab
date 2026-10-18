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

    handover the gate commit.promote on one symbol (docs/EVOLUTION.md §4a, T-14): an adjusted family's champion
             against the general champion's trades on that symbol over the same period. When it wins, the general
             family gets its next version without the symbol (one change, validated), that version becomes the
             champion (its rules on the other symbols are the champion's) and the old champion is archived
             (`prune`). A pinned general champion is never handed over. When the adjusted family has no active
             version left, a NEEDS_REVIEW asks the Executor to give the symbol back (a version that adds a symbol
             is not the evolver's to write: it only narrows).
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


def live_by_symbol(root: Path) -> dict[tuple[str, str], list[tuple[str, float]]]:
    out: dict[tuple[str, str], list[tuple[str, float]]] = {}
    try:
        with open(Path(root) / "results" / "data" / "trades.csv", encoding="utf-8", newline="") as f:
            for row in csv.DictReader(f):
                try:
                    out.setdefault((row["variant"], row["sym"]), []).append((row["t_out"], float(row["r"])))
                except (KeyError, TypeError, ValueError):
                    continue
    except OSError:
        pass
    return {k: sorted(v) for k, v in out.items()}


def handovers(ev, promote_g) -> list[str]:
    """Adjusted families that won their symbol: the general family stops trading it (see the module docstring)."""
    if (ev.cfg.get("specialize") or {}).get("handover", True) is False:
        return []
    import yaml
    from .deploy import write_handover
    port, bysym, out = ev.portfolio(), live_by_symbol(ev.root), []
    evs = ev.store.events()
    handed = {(e["family"], e.get("symbol")): e for e in evs if e.get("event") == "HANDOVER"}
    asked = {(e["family"], e.get("symbol")) for e in evs if e.get("event") == "NEEDS_REVIEW" and e.get("symbol")}
    for fam, entry in sorted(port.items()):
        entry = entry or {}
        vs = ev.versions(fam)
        champ = ev.champion(entry, ev.active(entry, vs))
        if champ is None:
            continue
        gdoc = yaml.safe_load(vs[champ].read_text(encoding="utf-8")) or {}
        if ((gdoc.get("meta") or {}).get("scope") or {}).get("type") != "general":
            continue
        for adj, syms in sorted(ev.adjusted_of(fam).items()):
            if len(syms) != 1:
                continue
            sym = syms[0]
            aent = port.get(adj) or {}
            achamp = ev.champion(aent, ev.active(aent, ev.versions(adj))) if adj in port else None
            if (fam, sym) in handed:
                if achamp is None and (fam, sym) not in asked:      # the owner is gone: give the symbol back
                    ev.store.event("NEEDS_REVIEW", fam, ev.now, symbol=sym, variant=f"{fam}@v{champ}",
                                   why=f"{adj} has no active version: give {sym} back to {fam} (a new version with it)")
                    out.append(f"{fam}: {sym} needs to go back")
                continue
            if achamp is None or sym not in ((gdoc.get("market") or {}).get("symbols") or []) or pf.pinned(entry, champ):
                continue
            new = bysym.get((f"{adj}@v{achamp}", sym)) or []
            if not new:
                continue
            old = [t for t in bysym.get((f"{fam}@v{champ}", sym)) or [] if t[0] >= new[0][0]]
            ver = promote_g.test(Sample.trades(new, base=Sample.trades(old)), family=fam,
                                 subject=f"handover:{adj}@v{achamp}:{sym}", record=False)
            if not ver or ev.limit(fam, entry, vs):
                continue
            nv = max(vs) + 1
            try:
                path = write_handover(ev.root, fam, vs[champ], f"{fam}@v{champ}", sym, f"{adj}@v{achamp}", ver.why, nv,
                                      ev.now)
            except ValueError as e:
                ev.store.event("REFUSED", fam, ev.now, symbol=sym, why=f"handover of {sym} to {adj}: {e}"[:300])
                continue
            pf.write(ev.root, fam, "promote", nv)
            pf.write(ev.root, fam, "prune", champ)
            ev.store.event("NEW", fam, ev.now, variant=f"{fam}@v{nv}", parent=f"{fam}@v{champ}", origin="handover",
                           change=f"-{sym}", why=f"{sym} handed over to {adj}@v{achamp}", path=path)
            ev.store.event("HANDOVER", fam, ev.now, variant=f"{fam}@v{nv}", symbol=sym, owner=f"{adj}@v{achamp}",
                           why=ver.why)
            out.append(f"{fam}: {sym} handed over to {adj}")
            break                                                # one new version per family per day
    return out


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
    done += handovers(ev, promote_g)
    return "evolver: " + ", ".join(done) if done else None
