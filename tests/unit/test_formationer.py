"""The Formationer (src/tradelab/formations/): a planted pattern is confirmed, noise is rejected, FDR counts
every formation, the holdout is never read, and only `status` and `results` of a formation file change.

The history is synthetic M1 (strategy.synthetic) in a real BarCache on disk, 7 months before the holdout and
2 months inside it. The planted pattern: every weekday from 10:00 to 11:00 UTC EURUSD drifts up by about two
M15 ATRs.
"""
import threading
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import numpy as np
import pytest
import yaml

from tradelab.broker.base import Bar
from tradelab.formations import data as fdata
from tradelab.formations import report as freport
from tradelab.formations import run as frun
from tradelab.formations.spec import claim_warnings, detect_doc, trade_doc, write_verdict
from tradelab.formations.study import Events, bh_qvalues, bracket, pooled
from tradelab.market.bar_cache import BarCache
from tradelab.research.backfill import add_months, holdout_start
from tradelab.strategy import synthetic

UTC = timezone.utc
NOW = datetime.now(UTC)
HO = holdout_start(NOW)
FIRST = add_months(HO, -7)
LAST = add_months(HO, 2)


def formation(fid, detect, tf, horizon, move=1.0, direction="with", symbols=("EURUSD",)):
    return {"formation": "1", "id": fid, "name": fid.replace("_", " "), "kind": "timing",
            "source": {"type": "discovered", "ref": "test", "summary": "test"},
            "description": "test", "market": {"symbols": list(symbols), "timeframes": [tf]},
            "indicators": {"atr": {"fn": "atr", "length": 14}},
            "detect": {"long": detect}, "claim": {"horizon": horizon, "direction": direction, "move_atr": move},
            "status": "untested"}


PLANTED = formation("planted_rise", 'time_is("10:00")', "M15", "1h")
NOISE = formation("noise_up_bar", "close > open", "M5", "15m")


class Source:
    name = "fake"

    def __init__(self, rows):
        self.rows = rows

    def fetch(self, symbol, tf, start, end):
        t = self.rows[:, 0]
        sel = self.rows[(t >= start.timestamp()) & (t < end.timestamp())]
        return [Bar(datetime.fromtimestamp(r[0], UTC), *map(float, r[1:])) for r in sel]


def planted_m1() -> np.ndarray:
    s = synthetic.m1("EURUSD", days=(LAST - FIRST).days, seed=11, start=FIRST)
    minute = (s.time % 86400) // 60
    wd = ((s.time // 86400 + 3) % 7)                                  # 0 = Monday
    drift = np.where((minute >= 600) & (minute < 660) & (wd < 5), 0.000027, 0.0)
    shift = np.cumsum(drift)
    rows = np.column_stack([s.time, s.open + shift - drift, s.high + shift, s.low + shift - drift, s.close + shift,
                            s.volume])
    rows[:, 2] = np.maximum(rows[:, 2], rows[:, [1, 4]].max(axis=1))
    rows[:, 3] = np.minimum(rows[:, 3], rows[:, [1, 4]].min(axis=1))
    return rows


@pytest.fixture(scope="module")
def cache(tmp_path_factory):
    c = BarCache(tmp_path_factory.mktemp("bars"), Source(planted_m1()))
    c.ensure("EURUSD", "M1", add_months(HO, -13), LAST)
    return c


@pytest.fixture
def root(tmp_path):
    (tmp_path / "formations").mkdir()
    for f in (PLANTED, NOISE):
        (tmp_path / "formations" / f"{f['id']}.yaml").write_text(
            "# a comment that must survive\n" + yaml.safe_dump(f, sort_keys=False), encoding="utf-8")
    return tmp_path


def run(root, cache, fid, **kw):
    f = yaml.safe_load((root / "formations" / f"{fid}.yaml").read_text(encoding="utf-8"))
    return frun.evaluate(root, root / "data", f, cache, threading.Event(), NOW, "1Y", **kw)


# ---------------- the data ----------------
def test_the_fast_loader_builds_the_same_bars_as_the_bar_cache(cache):
    a, b = add_months(HO, -3), add_months(HO, -2)
    got = fdata.series(cache, "EURUSD", ["M15", "H4", "D1"], a, b)
    for tf in ("M15", "H4", "D1"):
        ref = cache.load("EURUSD", tf, a, b, until=b)
        ref = [x for x in ref if x.time.timestamp() + {"M15": 900, "H4": 14400, "D1": 86400}[tf] <= b.timestamp()]
        s = got[tf]
        assert len(s) == len(ref) > 0, tf
        assert np.allclose(s.time, [x.time.timestamp() for x in ref])
        assert np.allclose(s.high, [x.high for x in ref]) and np.allclose(s.close, [x.close for x in ref])


# ---------------- verdicts ----------------
def test_a_planted_pattern_is_confirmed(root, cache):
    status, res, extra = run(root, cache, "planted_rise")
    assert res["events"] >= 100
    assert res["excess_r"] > 0.05 and res["ci"][0] > 0             # in R: the same hour's baseline rides part of the
    assert res["q"] < 0.10                                          # drift, and the easy 1-ATR target caps the trade
    assert any("target first" in w for w in res["warnings"])        # ... which the claim warning says
    assert res["backtest"]["trades"] >= 100 and res["backtest"]["e_r"] > 0.1
    assert status == "confirmed", res["why"]


def test_noise_is_rejected_and_its_trade_only_screened(root, cache):
    status, res, _ = run(root, cache, "noise_up_bar")
    assert res["events"] > 1000
    assert abs(res["excess_r"]) < 0.1 and res["ci"][1] < frun.MIN_EFFECT
    assert status == "rejected", res["why"]
    assert res["backtest"]["screen"] and res["backtest"]["trades"] > 1000    # every formation shows its trade after costs
    assert "after costs" in res["why"]


def test_a_formation_moving_against_its_claim_has_its_inverse_tested(tmp_path, cache):
    f = dict(PLANTED, id="planted_fade", claim={"horizon": "1h", "direction": "against", "move_atr": 1.0, "probability": 0.6})
    assert trade_doc(f)["open"] == {"short": {"trigger": 'time_is("10:00")', "order": {"type": "market"}}}
    (tmp_path / "formations").mkdir()
    (tmp_path / "formations" / "planted_fade.yaml").write_text(yaml.safe_dump(f, sort_keys=False), encoding="utf-8")
    data = tmp_path / "data"
    msg = frun.step(tmp_path, data, cache, threading.Event(), now=NOW, period="1Y")      # the real mini-backtest
    orig = yaml.safe_load((tmp_path / "formations" / "planted_fade.yaml").read_text(encoding="utf-8"))
    assert orig["status"] == "rejected" and "moves the other way" in orig["results"]["why"], msg
    assert orig["results"]["excess_r"] < -0.05 and orig["results"]["q"] < 0.05
    assert orig["results"]["inverse"] == {"id": "planted_fade_inverse", "status": "confirmed",
                                          "file": "formations/planted_fade_inverse.yaml"}
    p = tmp_path / "formations" / "planted_fade_inverse.yaml"
    inv = yaml.safe_load(p.read_text(encoding="utf-8"))
    assert p.read_text(encoding="utf-8").startswith("# Written by the Formationer: the inverse of planted_fade")
    assert inv["status"] == "confirmed" and inv["source"]["type"] == "inverted" and inv["claim"]["direction"] == "with"
    assert "probability" not in inv["claim"] and inv["detect"] == f["detect"]          # the same detection
    r = inv["results"]
    assert r["excess_r"] == -orig["results"]["excess_r"] and r["inverted_from"] == "planted_fade"
    assert r["backtest"]["trades"] >= 100 and r["backtest"]["e_r"] > 0.1 and r["q"] == orig["results"]["q"]
    assert trade_doc(inv)["open"]["long"]["trigger"] == 'time_is("10:00")'          # the inverse trades the rise
    assert "Together with [planted_fade]" in (tmp_path / "results/formations/planted_fade_inverse.md").read_text()
    assert "planted_fade_inverse" in (tmp_path / "results/formations/INDEX.md").read_text()
    assert len(frun.read_tests(data)) == 1                                           # one trial: p is two-sided
    assert frun.pick(tmp_path) is None and frun.library(tmp_path) == [tmp_path / "formations" / "planted_fade.yaml"]
    frun.write_inverse(tmp_path, orig, None, NOW)                                    # a re-test without the move
    assert yaml.safe_load(p.read_text(encoding="utf-8"))["status"] == "rejected"


def test_too_few_events_need_more_data(root, cache):
    f = dict(PLANTED, id="rare", detect={"long": 'time_is("10:00") and day_of_month() == 15'})
    (root / "formations" / "rare.yaml").write_text(yaml.safe_dump(f, sort_keys=False), encoding="utf-8")
    status, res, _ = run(root, cache, "rare")
    assert res["events"] < 100 and status == "needs_more_data"


def test_an_edge_that_does_not_pay_after_costs_is_rejected(root, cache):
    fake = lambda doc, sym, tf, a, b, cache=None: {"trades_r": [-0.2] * 60 + [0.1] * 60, "trades": 120}   # noqa: E731
    status, res, _ = run(root, cache, "planted_rise", backtest=fake)
    assert status == "rejected" and "doesn't pay" in res["why"]


def _costly(doc, sym, tf, a, b, cache=None):
    """A market where the round trip costs 0.5 ATR: a 1-ATR stop loses, a wide one keeps the edge (I-015)."""
    w = doc["close"]["stop_loss"]["atr"]
    rs = [-0.2] * 60 + [0.1] * 60 if w == 1.0 else [0.3] * 80 + [-0.1] * 40
    return {"trades_r": rs, "trades": len(rs), "cost_r": round(0.5 / w, 4)}


def test_an_edge_that_loses_on_a_1_atr_stop_gets_one_cost_aware_bracket(root, cache):
    stops = []

    def bt(doc, *a, **k):
        stops.append(doc["close"]["stop_loss"]["atr"])
        return _costly(doc, *a, **k)
    status, res, extra = run(root, cache, "planted_rise", backtest=bt)
    assert stops == [1.0, 2.5]                                             # 5 x 0.5 ATR of costs, once, no sweep
    b = res["backtest"]
    assert b["e_r"] < 0 and b["cost_atr"] == 0.5 and b["bracket"]["stop_atr"] == 2.5
    assert b["bracket"]["status"] == "confirmed" and status == "confirmed" and "2.5-ATR stop" in res["why"]
    freport.write_report(root, yaml.safe_load((root / "formations/planted_rise.yaml").read_text()), status, res, extra)
    assert "traded once more with a 2.5-ATR stop" in (root / "results/formations/planted_rise.md").read_text()
    cheap = lambda doc, *a, **k: {**_costly(doc, *a, **k), "cost_r": 0.1}   # noqa: E731 - 0.1 ATR: no bracket
    status, res, _ = run(root, cache, "planted_rise", backtest=cheap)
    assert status == "rejected" and res["backtest"]["bracket"] == "not needed"


def test_a_verdict_from_before_the_bracket_gets_only_the_bracket_test(root, cache):
    p = root / "formations" / "planted_rise.yaml"
    old = {"tested": "2026-10-01", "study_v": frun.STUDY_V, "events": 713, "excess_atr": 0.6, "q": 0.005,
           "backtest": {"trades": 120, "e_r": -0.05}, "why": "edge +0.60 ATR (q 0.005) doesn't pay: -0.05R after costs"}
    write_verdict(p, "rejected", old)
    (root / "formations" / "noise_up_bar.yaml").unlink()
    assert frun.pick(root) == p
    msg = frun.step(root, root / "data", cache, threading.Event(), now=NOW, period="1Y", backtest=_costly)
    f = yaml.safe_load(p.read_text(encoding="utf-8"))
    assert f["status"] == "confirmed" and f["results"]["backtest"]["bracket"]["stop_atr"] == 2.5, msg
    assert f["results"]["excess_atr"] == 0.6 and not frun.read_tests(root / "data")   # no new event study
    assert frun.pick(root) is None


# ---------------- FDR ----------------
def test_bh_qvalues():
    assert bh_qvalues([0.01, 0.04, 0.03]) == pytest.approx([0.03, 0.04, 0.04])
    assert bh_qvalues([0.02], m=34) == pytest.approx([0.68])            # the untested count as p = 1
    rng = np.random.default_rng(3)
    q = bh_qvalues(list(rng.uniform(size=200)))
    assert min(q) > 0.1                                                 # pure noise: nothing passes


def test_fdr_counts_every_formation_ever_tested_and_the_untested(root, cache):
    for i in range(30):                                                 # 30 more formations, never tested
        f = dict(NOISE, id=f"idle_{i:02d}")
        (root / "formations" / f"idle_{i:02d}.yaml").write_text(yaml.safe_dump(f, sort_keys=False), encoding="utf-8")
    data = root / "data"
    frun.registry(data).parent.mkdir(parents=True)
    frun.registry(data).write_text('{"id": "old", "p": 0.02}\n', encoding="utf-8")
    q = frun.qvalues(root, data)
    assert q[0] == pytest.approx(0.02 * 33)                             # 1 test + 32 formations never tested
    run(root, cache, "noise_up_bar", backtest=lambda *a, **k: {"trades_r": [], "trades": 0})
    assert len(frun.read_tests(data)) == 2                              # every run is recorded


def test_pooled_clusters_by_day():
    xs = [1.0, 1.2, -1.0, -0.8, 0.9, 1.1]
    one = pooled(xs, list(range(6)))
    days = pooled(xs, [0, 0, 1, 1, 2, 2])
    assert one["mean"] == days["mean"] and days["se"] > one["se"] and days["days"] == 3


# ---------------- the holdout ----------------
def test_the_holdout_is_never_read(root, cache, monkeypatch):
    seen = []
    m1 = fdata.m1
    monkeypatch.setattr(fdata, "m1", lambda c, s, a, b: (seen.append(b), m1(c, s, a, b))[1])
    fdata.clear()
    ends = []

    def backtest(doc, sym, tf, a, b, cache=None):
        ends.append(b)
        return {"trades_r": [0.5, -0.2] * 60, "trades": 120}

    run(root, cache, "planted_rise", backtest=backtest)
    assert seen and max(seen) <= HO and ends and max(ends) <= HO
    rows = fdata.m1(cache, "EURUSD", FIRST, HO)
    assert rows[:, 0].max() < HO.timestamp()


# ---------------- the file, step() and the reports ----------------
def test_write_verdict_changes_only_status_and_results(tmp_path):
    src = Path(__file__).resolve().parents[2] / "formations" / "archive" / "pdh_sweep_reversal.yaml"
    p = tmp_path / "pdh_sweep_reversal.yaml"
    p.write_text("# a comment\n" + src.read_text(encoding="utf-8"), encoding="utf-8")   # (the real file may already
    # carry a results: block from the Formationer's pass, which a comment after it would belong to)
    before = yaml.safe_load(p.read_text(encoding="utf-8"))
    write_verdict(p, "rejected", {"events": 5, "ci": [0.1, 0.2], "why": "x"})
    write_verdict(p, "confirmed", {"events": 7, "why": "y"})             # replaces, doesn't stack
    text = p.read_text(encoding="utf-8")
    after = yaml.safe_load(text)
    assert after["status"] == "confirmed" and after["results"] == {"events": 7, "why": "y"}
    assert {k: v for k, v in after.items() if k not in ("status", "results")} == \
        {k: v for k, v in before.items() if k not in ("status", "results")}
    assert text.count("results:") == 1 and text.startswith("# a comment\n")
    with pytest.raises(ValueError):
        write_verdict(p, "great", None)


def test_step_tests_one_formation_per_call(root, cache):
    data = root / "data"
    done = []
    fake = lambda doc, sym, tf, a, b, cache=None: {"trades_r": [0.4, -0.1] * 60, "trades": 120}   # noqa: E731
    while (msg := frun.step(root, data, cache, threading.Event(), now=NOW, period="1Y", backtest=fake)) is not None:
        done.append(msg)
        assert len(done) <= 2
    assert [m.split(":")[0] for m in done] == ["noise_up_bar", "planted_rise"]
    for fid, want in (("noise_up_bar", "rejected"), ("planted_rise", "confirmed")):
        f = yaml.safe_load((root / "formations" / f"{fid}.yaml").read_text(encoding="utf-8"))
        assert f["status"] == want and f["results"]["report"] == f"results/formations/{fid}.md"
        assert (root / "results" / "formations" / f"{fid}.md").exists()
    index = (root / "results" / "formations" / "INDEX.md").read_text(encoding="utf-8")
    assert "confirmed 1" in index and "rejected 1" in index
    assert "# a comment that must survive" in (root / "formations" / "planted_rise.yaml").read_text(encoding="utf-8")


def test_one_step_at_a_time_and_the_brief_line(root, cache):
    data = root / "data"
    (data / "formations").mkdir(parents=True)
    (data / "formations" / "step.lock").write_text("x", encoding="utf-8")
    assert frun.step(root, data, cache, threading.Event(), now=NOW, period="1Y").startswith("busy")
    (data / "formations" / "step.lock").unlink()
    fake = lambda doc, sym, tf, a, b, cache=None: {"trades_r": [0.4, -0.1] * 60, "trades": 120}   # noqa: E731
    before = datetime.now(UTC) - timedelta(seconds=5)
    frun.step(root, data, cache, threading.Event(), now=NOW, period="1Y", backtest=fake)
    frun.step(root, data, cache, threading.Event(), now=NOW, period="1Y", backtest=fake)
    assert not (data / "formations" / "step.lock").exists()
    line, why = freport.brief(root, before, datetime.now(UTC) + timedelta(seconds=5))
    assert line.startswith("FORMS   confirmed planted_rise | needs data 0 | rejected 1 | untested 0")
    assert why == ["formation confirmed planted_rise → formations/planted_rise.md"]


def test_a_stopped_step_leaves_the_formation_untested(root, cache):
    stop = threading.Event()
    stop.set()
    assert frun.step(root, root / "data", cache, stop, now=NOW, period="1Y").endswith("paused")
    assert all(yaml.safe_load(p.read_text(encoding="utf-8"))["status"] == "untested"
               for p in (root / "formations").glob("*.yaml"))


def test_detect_and_trade_documents_carry_the_claim():
    d, t = detect_doc(PLANTED), trade_doc(PLANTED)
    assert d["open"]["long"]["trigger"] == 'time_is("10:00")' and d["session"]["max_hold"] == "1h"
    assert t["close"] == {"stop_loss": {"atr": 1.0}, "take_profit": {"atr": 1.0}, "time_exit": "1h"}


def test_the_regime_is_the_atr_tercile_within_its_hour_from_earlier_bars_only():
    from tradelab.formations.study import REGIME_MIN, regimes
    t = np.arange(0, 3600 * 24 * 150, 3600, dtype=np.float64) + 1_750_000_000 // 86400 * 86400
    hour = ((t // 3600) % 24).astype(np.int64)
    atr = np.where(hour == 14, 10.0, 1.0) + np.random.default_rng(1).uniform(0, 0.5, len(t))   # 14:00 is always busy
    reg = regimes(atr, t, hour)
    for h in (3, 14):
        got = np.bincount(reg[(hour == h) & (reg >= 0)], minlength=3)
        assert got.min() >= 25                                         # every hour has all three regimes
        assert (reg[hour == h][:REGIME_MIN] == -1).all()               # no regime before enough history
    # no look-ahead (I-013): what comes later never changes an earlier bar's regime
    later = atr.copy()
    later[len(t) // 2:] *= 5                                           # a volatile second half
    assert (regimes(later, t, hour)[: len(t) // 2] == reg[: len(t) // 2]).all()
    for k in (500, 1700, 3000):
        assert (regimes(atr[:k], t[:k], hour[:k]) == reg[:k]).all()
    # it adapts: deep in the volatile half, a bar of the old size reads as a calm one
    k = int(np.flatnonzero((hour == 3) & (t > t[-1] - 20 * 86400))[0])
    quiet = later.copy()
    quiet[k] = atr[k]
    assert regimes(quiet, t, hour)[k] == 0


def test_a_verdict_from_an_older_study_is_tested_again_after_the_untested(root, cache):
    from tradelab.formations.study import STUDY_V
    data = root / "data"
    fake = lambda doc, sym, tf, a, b, cache=None: {"trades_r": [0.4, -0.1] * 60, "trades": 120}   # noqa: E731
    while frun.step(root, data, cache, threading.Event(), now=NOW, period="1Y", backtest=fake) is not None:
        pass
    p = root / "formations" / "planted_rise.yaml"
    f = yaml.safe_load(p.read_text(encoding="utf-8"))
    assert f["results"]["study_v"] == STUDY_V and frun.pick(root) is None
    old = {k: v for k, v in f["results"].items() if k != "study_v"}               # as the year-tercile pass wrote it
    write_verdict(p, "confirmed", old)
    hand = root / "formations" / "noise_up_bar.yaml"
    write_verdict(hand, "rejected", None)                                         # rejected by hand: no results
    assert frun.pick(root) == p
    msg = frun.step(root, data, cache, threading.Event(), now=NOW, period="1Y", backtest=fake)
    assert msg.startswith("planted_rise: ")
    assert yaml.safe_load(p.read_text(encoding="utf-8"))["results"]["study_v"] == STUDY_V
    assert frun.pick(root) is None                                                # the hand verdict stays
    assert len(frun.read_tests(data)) == 3                                        # the re-test is a new trial (FDR)


# ---------------- study 3: the claim as a trade (owner, 2026-10-06) ----------------
def test_the_bracket_trade_in_r():
    """Entry at the next bar's open; stop 1 ATR, target 2 ATR; ATR = 1. Bar 0 is the event."""
    o = np.array([100.0, 100.0, 100.5, 101.0, 100.0])
    h = np.array([100.0, 100.8, 102.3, 101.2, 100.2])
    lo = np.array([100.0, 99.5, 100.4, 100.6, 99.8])
    c = np.array([100.0, 100.5, 101.0, 100.9, 100.1])
    atr = np.ones(5)
    end = np.array([4, 4, 4, 4, 4])
    r, hit = bracket(np.array([0]), 1.0, o, h, lo, c, end, atr, 2.0)
    assert r[0] == pytest.approx(2.0) and hit[0] == 1                  # long: the target (102) on bar 2
    r, hit = bracket(np.array([0]), -1.0, o, h, lo, c, end, atr, 2.0)
    assert r[0] == pytest.approx(-1.0) and hit[0] == 0                 # short: the stop (101) on bar 2
    r, _ = bracket(np.array([0]), 1.0, o, h, lo, c, end, atr, 5.0)
    assert r[0] == pytest.approx(0.1)                                   # neither: closed at the horizon (100.1)
    both_h, both_l = h.copy(), lo.copy()
    both_h[1], both_l[1] = 102.5, 98.5
    r, _ = bracket(np.array([0]), 1.0, o, both_h, both_l, c, end, atr, 2.0)
    assert r[0] == pytest.approx(-1.0)                                  # one bar touches both: the stop
    gap_o, gap_l = o.copy(), lo.copy()
    gap_o[2], gap_l[2] = 98.0, 97.5
    r, _ = bracket(np.array([0]), 1.0, gap_o, h, gap_l, c, end, atr, 5.0)
    assert r[0] == pytest.approx(-2.0)                                  # a gap through the stop fills at the open


def test_a_bar_touching_both_is_settled_on_its_minutes_and_the_inverse_is_measured_not_negated():
    """Study 4: bar 1 (M30, opens at t=1800) touches the target (102) and the stop (99) of a long entered at 100;
    its minutes decide (the short's 101 stop and 98 target too). And the short side of the same bar is its own trade, not the long's R negated."""
    o, c = np.array([100.0, 100.0, 100.0]), np.array([100.0, 100.0, 100.0])
    h, lo = np.array([100.0, 102.5, 100.0]), np.array([100.0, 97.5, 100.0])
    atr, end = np.ones(3), np.array([2, 2, 2])
    t_open, t_close = np.array([0.0, 1800.0, 3600.0]), np.array([1800.0, 3600.0, 5400.0])
    up_first = np.array([[1800, 100, 102.5, 100.0, 102], [1860, 102, 102.0, 97.5, 99]], dtype=float)
    down_first = np.array([[1800, 100, 100.0, 97.5, 99], [1860, 99, 102.5, 99.0, 102]], dtype=float)
    both_in_one = np.array([[1800, 100, 102.5, 97.5, 100]], dtype=float)
    inside = lambda m: (m[:, 0], m[:, 2], m[:, 3], t_open, t_close)   # noqa: E731
    r = lambda sgn, m: bracket(np.array([0]), sgn, o, h, lo, c, end, atr, 2.0, inside=inside(m))[0][0]   # noqa: E731
    assert r(1.0, up_first) == pytest.approx(2.0)                       # its minutes reached the target first
    assert r(1.0, down_first) == pytest.approx(-1.0)                    # the stop first
    assert r(1.0, both_in_one) == pytest.approx(-1.0)                   # one minute touched both: the stop
    assert r(-1.0, up_first) == pytest.approx(-1.0) and r(-1.0, down_first) == pytest.approx(2.0)
    # without M1 both sides lose on that bar: the inverse of a claim isn't its excess negated
    assert bracket(np.array([0]), 1.0, o, h, lo, c, end, atr, 2.0)[0][0] == bracket(np.array([0]), -1.0, o, h, lo, c, end, atr, 2.0)[0][0] == -1.0


def test_claim_warnings():
    f = formation("x", "close > open", "M15", "2d")
    assert any("192 bars of the M15 ATR" in w for w in claim_warnings(f))
    f["indicators"]["atr"]["tf"] = "D1"                                 # a daily ATR: 2 bars, fine
    assert claim_warnings(f) == []
    assert claim_warnings(formation("y", "close > open", "H1", "1d")) == []
    assert any("target first 75%" in w for w in claim_warnings(formation("z", "close > open", "H1", "1d"), 0.75))


def test_an_inconclusive_formation_whose_trade_surely_loses_is_rejected(root, cache, monkeypatch):
    def noisy(f, sym, tf, data, start, m1=None):                               # an event study that decides nothing
        x = np.random.default_rng(1).normal(0, 3.0, 300)
        x = x - x.mean() + 0.05                                         # mean +0.05 R, the interval about ±0.3
        ev = Events(f"{sym}@{tf}", bars=1000, signals=300)
        for i in range(300):
            ev.excess.append(float(x[i]))
            ev.fwd.append(0.0)
            ev.hit.append(0.0)
            ev.base_hit.append(0.0)
            ev.day.append(i)
            ev.time.append(float(i * 86400))
            ev.side.append("long")
            ev.regime.append("mid")
        return ev

    def losing(doc, sym, tf, a, b, cache=None):
        return {"trades_r": [-0.4, 0.2] * 150, "trades": 300}

    monkeypatch.setattr(frun, "study_track", noisy)
    status, res, _ = run(root, cache, "planted_rise", backtest=losing)
    assert status == "rejected" and res["why"].startswith("doesn't pay"), res["why"]
    assert res["backtest"]["screen"] and res["backtest"]["e_r"] == pytest.approx(-0.1)
    status, res, _ = run(root, cache, "planted_rise", backtest=lambda *a, **k: {"trades_r": [0.1, -0.1] * 150,
                                                                                "trades": 300})
    assert status == "needs_more_data" and res["why"].startswith("inconclusive"), res["why"]


def test_a_lock_left_by_a_restarted_worker_is_stale(tmp_path):
    import os
    import socket
    lock = tmp_path / "step.lock"
    lock.write_text(f"2026-10-06T05:09:06+00:00 {os.getpid()} {socket.gethostname()}\n", encoding="utf-8")
    assert frun.lock_stale(lock)                                        # our own pid: a dead predecessor's lock
    lock.write_text(f"2026-10-06T05:09:06+00:00 {os.getpid()} another-host\n", encoding="utf-8")
    assert not frun.lock_stale(lock)                                    # another host's step: wait
    lock.write_text("2026-10-06T05:09:06+00:00\n", encoding="utf-8")
    assert not frun.lock_stale(lock)                                    # an old-format lock: only its age
    os.utime(lock, (0, 0))
    assert frun.lock_stale(lock)


def test_a_test_that_errored_is_tried_again_the_next_day(root):
    p = root / "formations" / "planted_rise.yaml"
    for q in (root / "formations").glob("*.yaml"):
        if q != p:
            write_verdict(q, "rejected", None)                                    # hand verdicts: never picked
    err = {"tested": "2026-10-05", "study_v": frun.STUDY_V, "error": "SpecError: indicator lv: unknown fn 'sr_levels'"}
    write_verdict(p, "needs_more_data", err)
    assert frun.pick(root) == p                                                   # an earlier day: tried again
    write_verdict(p, "needs_more_data", {**err, "tested": f"{date.today()}"})
    assert frun.pick(root) is None                                                # today's error waits a day


def test_upcoming_lists_the_next_tests_in_pick_order(root):
    assert frun.upcoming(root) == ["test noise_up_bar", "test planted_rise"]
    assert frun.upcoming(root, 1) == ["test noise_up_bar"]


def test_the_research_service_runs_several_formation_tests_side_by_side(root):
    """Owner, 2026-10-06: free cores take formation tests at once (they ran one at a time); a formation and its
    inverse never together; the lock is held while any runs."""
    from tradelab.research.planners import FormationsPlanner
    twin = formation("planted_rise_inverse", 'time_is("10:00")', "M15", "1h")   # shares its original's base id
    (root / "formations" / "planted_rise_inverse.yaml").write_text(yaml.safe_dump(twin, sort_keys=False), encoding="utf-8")
    data = root / "data"
    p = FormationsPlanner(root, data)
    p.refresh(NOW)
    assert [t.key for t in p.tasks] == ["noise_up_bar", "planted_rise", "planted_rise_inverse"]
    assert not any(t.exclusive for t in p.tasks) and p.left == 3
    a, b = p.next(2)
    p.started(a)
    p.started(b)                                                     # two at once
    assert frun._lock(data).exists() and set(p.inflight) == {"noise_up_bar", "planted_rise"}
    p.refresh(NOW)
    assert p.tasks == [] and p.left == 1                             # the inverse waits for its original
    twin_task = type(a)(a.lane, "planted_rise_inverse", "t", a.fn, (), kind="formations",
                        meta={"path": root / "formations" / "planted_rise_inverse.yaml"})
    with pytest.raises(RuntimeError):
        p.started(twin_task)                                         # refused even if a stale list offered it
    p.done(a, "error", "boom", 1.0)
    assert frun._lock(data).exists()                                 # b still runs
    p.done(b, "error", "boom", 1.0)
    assert not frun._lock(data).exists()
    assert yaml.safe_load((root / "formations" / "noise_up_bar.yaml").read_text())["status"] == "needs_more_data"
