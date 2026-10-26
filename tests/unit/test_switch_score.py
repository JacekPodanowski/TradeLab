"""decide.switch_better's score step (evidence/methods/climb.py switch_score): the tolerance on 3Y and 5Y."""
import random

from tradelab.evidence.methods.climb import switch_score
from tradelab.evolver.score import score

P = {"z": 1.3, "cost_multiple": 1.0, "n": 100}


def _series(mean, days=400, seed=1):
    rng = random.Random(seed)
    return {d: rng.gauss(mean, 1.0) for d in range(days)}


def _cell(series):
    return {"n": 300, "total": 50.0, "cost_r": 0.0, "series": series}


def _ctx(new3, new5, new10, old):
    return {"periods": {"3Y": {"new": _cell(new3), "old": _cell(old)}, "5Y": {"new": _cell(new5), "old": _cell(old)},
                        "10Y": {"new": _cell(new10), "old": _cell(old)}}}


def test_small_dip_inside_tol_switches():
    old = _series(0.10, seed=1)
    good = {d: r + 0.3 for d, r in old.items()}
    dip = {d: r - 0.002 for d, r in old.items()}                    # a hair under the old one's score
    gap = score(old) - score(dip)
    assert 0 < gap < 0.05
    assert switch_score(None, {**P, "tol": 0.05}, _ctx(dip, dip, good, old)).ok
    assert not switch_score(None, {**P, "tol": 0.0}, _ctx(dip, dip, good, old)).ok     # no tolerance: as before


def test_dip_beyond_tol_does_not_switch():
    old = _series(0.10, seed=1)
    good = {d: r + 0.3 for d, r in old.items()}
    low = {d: r - 0.3 for d, r in old.items()}
    assert score(old) - score(low) > 0.05
    assert not switch_score(None, {**P, "tol": 0.05}, _ctx(low, good, good, old)).ok


def test_ten_year_gain_still_required():
    old = _series(0.10, seed=1)
    assert not switch_score(None, {**P, "tol": 0.05}, _ctx(old, old, old, old)).ok
