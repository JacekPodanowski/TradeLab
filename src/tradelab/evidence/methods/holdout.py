"""The holdout exam's methods (T-20, docs/EVIDENCE.md §2): `dsr` and `pbo`.

dsr   the Deflated Sharpe Ratio of the version's pre-holdout trades: the probability that its per-trade Sharpe
      beats what the best of N unskilled tries reaches by luck. N and the spread of the tries' Sharpe come from
      the family's pool in the ledger (every variant ever tried), plus ctx.extra_trials.
pbo   the Probability of Backtest Overfitting over ctx.matrix = {variant: [mean R per month]}: how often the
      in-sample best variant lands in the bottom half out of sample, over every half/half split of the months.
"""
from __future__ import annotations

import statistics

from ..gates import Step
from ..stats import deflated_sharpe, pbo as pbo_
from . import method


def trials(ctx) -> tuple[int, float | None]:
    """(N tries, the variance of their Sharpe estimates or None) for the family's pool."""
    rows = ctx["ledger"].pool(ctx["pool"]) if ctx.get("ledger") is not None and ctx.get("pool") else []
    n = len(rows) + int(ctx.get("extra_trials") or 0) + 1         # + the version itself
    srs = [r["sr"] for r in rows if r.get("sr") is not None] + list(ctx.get("trial_srs") or [])
    return n, statistics.pvariance(srs) if len(srs) >= 2 else None


@method("dsr")
def dsr(s, p, ctx) -> Step:
    s = ctx.get("pre") or s                          # the exam: the trades before the holdout (ctx.pre)
    if s.values is None or s.n < 3:
        return Step(False, f"DSR: {s.n} trades")
    n, var = trials(ctx)
    d = deflated_sharpe(s.values, n, var)
    num = {"dsr": d["dsr"], "sr": d["sr"], "sr0": d["sr0"], "trials": n}
    if d["dsr"] is None:
        return Step(False, "DSR: not measurable", num)
    need = float(p["min"])
    ok = d["dsr"] >= need
    return Step(ok, f"DSR {d['dsr']:.2f} {'≥' if ok else '<'} {need:g} (Sharpe/trade {d['sr']:+.3f} vs luck "
                    f"{d['sr0']:+.3f} over {n} tries)", num)


@method("pbo")
def pbo(s, p, ctx) -> Step:
    r = pbo_(ctx.get("matrix") or {}, p.get("blocks"))
    num = {"pbo": r["pbo"], "pbo_variants": r["variants"], "pbo_splits": r["splits"]}
    if r["pbo"] is None:
        ok = bool(p.get("pass_when_unmeasurable", True))
        return Step(ok, f"PBO not measurable: {r['why']}", num)
    most = float(p["max"])
    ok = r["pbo"] <= most
    return Step(ok, f"PBO {r['pbo']:.2f} {'≤' if ok else '>'} {most:g} ({r['variants']} variants, "
                    f"{r['splits']} splits of {r['blocks']} months)", num)
