"""`online_fdr`: LORD++ over a pool's stream of tests (T-18, docs/EVIDENCE.md §4).

Benjamini-Hochberg looks at every test ever run at once and may change an old decision when new tests arrive.
Research is a stream: each family's tests come one search after another. LORD++ gives each test its own level
when it is run: the pool starts with alpha-wealth w0; every test spends some, and every discovery earns wealth
back, so a productive family gets more room and a barren one less, with the false-discovery rate at `alpha`
at every point in time (Javanmard & Montanari 2018; Ramdas, Yang, Wainwright & Jordan 2017).

The stream is the pool's trials in the ledger, in order. Tests that count but can't be discoveries (a neighbour,
a screened-out candidate, a research job's sweep variant) spend their level too.
"""
from __future__ import annotations

from ..gates import Step
from ..stats import lord_levels
from . import method


@method("online_fdr")
def online_fdr(s, p, ctx) -> Step:
    alpha = float(p["alpha"])
    w0 = float(p.get("w0", 0.5)) * alpha
    extra = int(ctx.get("extra_m") or 0)
    rows = ctx["ledger"].pool(ctx["pool"]) if ctx.get("ledger") is not None and ctx.get("pool") else []
    ps = [1.0] * extra + [r.get("p") for r in rows]
    can = [False] * extra + [bool(r.get("discovery", True)) for r in rows]
    tid = ctx.get("trial_id")
    idx = next((extra + i for i, r in enumerate(rows) if tid and r.get("id") == tid), None)
    if idx is None:                                   # not recorded: judged as the next test in the stream
        ps.append(ctx["num"].get("p", ctx.get("p")))
        can.append(True)
        idx = len(ps) - 1
    levels, found = lord_levels(ps, can, alpha, w0)
    mine, level = ps[idx], levels[idx]
    num = {"alpha_t": level, "discoveries": sum(found[:idx]), "t": idx + 1}
    if mine is None:
        return Step(False, f"no p-value (LORD++ test {idx + 1})", num)
    ok = found[idx]
    return Step(ok, f"p {mine:.3g} {'≤' if ok else '>'} level {level:.3g} (LORD++ test {idx + 1}, "
                    f"{num['discoveries']} earlier discoveries)", num)
