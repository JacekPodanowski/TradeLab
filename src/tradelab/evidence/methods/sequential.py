"""`sequential`: an always-valid test for the demo (T-17, docs/EVIDENCE.md §4).

The demo's results arrive every day, and the promote / retire checks look at them every day. A fixed-sample
interval checked every day is wrong far more often than its level says (each look is another chance for noise).
A confidence sequence holds at every look at once, so it can be checked daily and stops as soon as the answer
is clear, without waiting for a planned sample size.

    vs: zero     the sample's mean E (day-clustered)          retire: side below (E < 0)
    vs: base     the sample minus its base, the same days     promote: side above (better than the champion)

Result: pass when the whole sequence is on `side`, fail when it's clearly on the other side (the answer is
known, and it's no), continue otherwise.
"""
from __future__ import annotations

from ..gates import Step
from ..stats import cs_halfwidth, paired_difference
from . import method


def _r(x) -> str:
    return "-" if x is None else f"{x:+.2f}"


@method("sequential")
def sequential(s, p, ctx) -> Step:
    conf, side, vs = float(p["conf"]), p.get("side", "above"), p.get("vs", "zero")
    t_star = float(p.get("t_star", 100))
    alpha = 2 * (1 - conf)                    # a two-sided sequence at 1 - alpha: each one-sided bound holds at conf
    if vs == "base":
        if s.base is None or s.values is None or s.base.values is None:
            return Step(False, "sequential: no base to compare with")
        d = paired_difference(s.values, s.days, s.base.values, s.base.days, conf)
        est, se, k, what = d["d"], d["se"], d["days"], "d"
    else:
        st = s.stats()
        est, se, k, what = st["e"], st["se"], st["k"], "E"
    if est is None or se is None or k < 2:
        return Step(None, f"sequential: {what} not measurable yet", {"cs_lo": None, "cs_hi": None})
    h = cs_halfwidth(se, k, alpha, t_star)
    lo, hi = est - h, est + h
    num = {"cs_est": est, "cs_lo": lo, "cs_hi": hi, "cs_days": k}
    band = f"{what} {_r(est)}R, always-valid {conf:.0%} [{_r(lo)}, {_r(hi)}] after {k} days"
    if side == "above":
        return Step(True if lo > 0 else False if hi < 0 else None, band, {**num, "side": "above" if lo > 0 else "below" if hi < 0 else "open"})
    return Step(True if hi < 0 else False if lo > 0 else None, band, {**num, "side": "below" if hi < 0 else "above" if lo > 0 else "open"})
