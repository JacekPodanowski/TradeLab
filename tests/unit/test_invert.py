"""Inverting a clear loser (IDEAS.md I-012, T-22): the inverted file, the same trades from the other side in the
backtester, the gate `screen.invert`, the ledger count, and the analyzer's INVERT candidates."""
import random
import shutil
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest
import yaml

from tradelab.analyzer import invert as A
from tradelab.backtest.engine import BackfillEngine
from tradelab.broker.base import Bar
from tradelab.evidence import Ledger, Sample, gate
from tradelab.execution.costs import Costs
from tradelab.market.bar_cache import resample
from tradelab.evidence.stats import direction_placebo, timing_placebo
from tradelab.strategy.invert import InvertError, flip, invert, invertible, write

ROOT = Path(__file__).resolve().parents[2]
UTC = timezone.utc
T0 = datetime(2026, 3, 2, tzinfo=UTC)
FREE = {"EURUSD": Costs("EURUSD", 0.0, 0.0, 0.0)}
DAYS = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]


def base_doc(**close):
    return {"tsf": "1.1",
            "meta": {"id": "bt", "version": 1, "name": "bt", "author": "test", "created": "2026-10-01",
                     "scope": {"type": "general"}, "description": "[GENERAL] Works on: EURUSD.\nA test.", "tags": [],
                     "lineage": {"parent": None, "origin": "human", "changes": []}},
            "market": {"symbols": ["EURUSD"], "timeframes": ["M15"]},
            "session": {"timezone": "UTC", "days": DAYS, "max_hold": "3d"},
            "filters": {"long": ["volume >= 0"]},
            "open": {"long": {"trigger": "volume == 7"}, "short": {"trigger": "volume == 8"}, "one_position": True},
            "close": {"stop_loss": {"pct": 0.1}, "take_profit": {"r": 2}, **close}}


def lib_root(tmp_path) -> Path:
    root = tmp_path / "repo"
    for d in ("control", "config"):
        shutil.copytree(ROOT / d, root / d)
    (root / "strategies").mkdir()
    return root


# ---------------- the file ----------------
def test_an_inverted_file_mirrors_a_known_strategy(tmp_path):
    doc = yaml.safe_load((ROOT / "strategies/archive/pdh_pdl_sweep/v1.tsf.yaml").read_text(encoding="utf-8"))
    with pytest.raises(InvertError, match="close.break_even"):
        invert(doc, "pdh_pdl_sweep@v1")                                 # names the rule
    out = invert(doc, "pdh_pdl_sweep@v1", "2026-10-01", drop_management=True)
    assert out["meta"]["id"] == "pdh_pdl_sweep_inv" and out["meta"]["version"] == 1
    assert out["meta"]["lineage"] == {"parent": "pdh_pdl_sweep@v1", "origin": "invert",
                                      "changes": [{"path": "close.break_even", "from": "on", "to": "off"}]}
    assert out["open"]["short"] == doc["open"]["long"] and out["open"]["long"] == doc["open"]["short"]
    sl_long = "(lowest(low, $lookback) - $sl_pad_atr * atr)"
    assert out["close"]["take_profit"] == {"price": {"short": sl_long, "long": "(highest(high, $lookback) + $sl_pad_atr * atr)"}}
    assert out["close"]["stop_loss"]["price"]["short"] == f"(close + ($rr) * (close - {sl_long}))"
    assert "break_even" not in out["close"]
    assert [f["name"] for f in out["filters"]["short"]] == ["inv_min_atr", "inv_max_atr"]   # the same trades
    sides = {f["name"]: f.get("side") for f in out["evolution"]["optional_filters"]}
    assert sides == {"rsi_div_l": "short", "rsi_div_s": "long", "pd_range_normal": None}
    root = lib_root(tmp_path)
    shutil.copytree(ROOT / "strategies/archive/pdh_pdl_sweep", root / "strategies/pdh_pdl_sweep")
    p = write(root, "pdh_pdl_sweep@v1", drop_management=True)
    assert p == root / "strategies/pdh_pdl_sweep_inv/v1.tsf.yaml"
    with pytest.raises(InvertError, match="exists already"):
        write(root, "pdh_pdl_sweep@v1", drop_management=True)


def test_what_has_no_clean_mirror_is_refused_by_name():
    assert invertible(base_doc()) == "as_is"
    with pytest.raises(InvertError, match="take_profit is missing"):
        invert({**base_doc(), "close": {"stop_loss": {"pct": 0.1}}}, "bt@v1")
    with pytest.raises(InvertError, match="pips"):
        invert(base_doc(stop_loss={"pips": 10}), "bt@v1")
    with pytest.raises(InvertError, match="update: each_bar"):
        invert(base_doc(take_profit={"price": "close * 1.01", "update": "each_bar"}), "bt@v1")
    with pytest.raises(InvertError, match="mirror_of"):
        invert({**base_doc(), "open": {"long": {"trigger": "volume == 7"}, "short": {"mirror_of": "long"}}}, "bt@v1")
    assert invertible(base_doc(trailing={"type": "atr", "mult": 2})) == "drop_management"
    assert invertible({**base_doc(), "close": {"stop_loss": {"pct": 0.1}}}) is None
    out = invert(base_doc(), "bt@v1")
    assert out["filters"] == {"short": ["volume >= 0"]}                      # per-side filters swap sides
    stop = {**base_doc(), "open": {"long": {"trigger": "volume == 7", "order": {"type": "stop", "price": "high"}}}}
    assert invert(stop, "bt@v1")["open"]["short"]["order"] == {"type": "limit", "price": "high"}


# ---------------- the backtest: the same trades, from the other side ----------------
def _bars(prices: list[float], signals: dict[int, int]) -> list[Bar]:
    """M1 bars along `prices` (one price per minute); an M15 bar's first minute carries the signal volume."""
    out = []
    for k in range(1, len(prices)):
        t = T0 + timedelta(minutes=k - 1)
        o, c = prices[k - 1], prices[k]
        vol = signals.get((k - 1) // 15, 0) if (k - 1) % 15 == 0 else 0
        out.append(Bar(t, o, max(o, c), min(o, c), c, vol))
    return out


def _run(tmp_path, doc, name, m1):
    p = tmp_path / f"{name}.tsf.yaml"
    p.write_text(yaml.safe_dump(doc), encoding="utf-8")
    eng = BackfillEngine(costs=FREE)
    st = eng.start(p, "EURUSD", "M15", T0, m1[-1].time + timedelta(minutes=1), {"M15": []})
    st = eng.run_month(st, {"M15": resample(m1, "M15"), "M1": m1})
    return eng.finish(st)


def test_the_flip_takes_the_same_trades_from_the_other_side(tmp_path):
    rnd = random.Random(7)
    prices, px = [1.1], 1.1
    for _ in range(15 * 1500):
        px += rnd.choice((-1, 1)) * 0.0001                           # a pip a minute, levels 11 and 22 pips away
        prices.append(round(px, 5))
    signals = {k: rnd.choice((7, 8)) for k in range(0, 1500, 4)}
    grid = base_doc(stop_loss={"price": {"long": "close - 0.0011", "short": "close + 0.0011"}})   # levels on the
    orig = _run(tmp_path, grid, "orig", _bars(prices, signals))                  # price grid: no rounding apart
    inv = _run(tmp_path, invert(grid, "bt@v1"), "inv", _bars(prices, signals))
    assert orig["trades"] >= 20 and inv["trades"] == orig["trades"]
    for a, b in zip(orig["trade_log"], inv["trade_log"]):
        assert a[0] == b[0] and {a[2], b[2]} == {"long", "short"}         # same entry, the other side
        if a[4] in ("SL", "TP") and b[4] in ("SL", "TP"):
            assert a[1] == b[1] and b[3] == pytest.approx(-a[3] / 2, abs=0.02)   # risk 2x, the result mirrored
    assert inv["exits"].get("TP", 0) == orig["exits"].get("SL", 0)


def test_a_planted_strong_losers_flip_wins_in_the_backtest(tmp_path):
    prices, signals = [1.1], {}
    for k in range(40):                                              # every long signal is followed by a fall
        signals[4 * k] = 7                                           # (a block is 60 minutes: 4 M15 bars)
        prices += [1.1] * 15 + [round(1.1 - 0.00005 * j, 5) for j in range(1, 31)] + [1.1]
        prices += [1.1] * 14
    orig = _run(tmp_path, base_doc(), "orig", _bars(prices, signals))
    inv = _run(tmp_path, invert(base_doc(), "bt@v1"), "inv", _bars(prices, signals))
    assert orig["trades"] >= 20 and orig["mean_r"] == pytest.approx(-1.0, abs=0.05)
    assert inv["mean_r"] == pytest.approx(0.5, abs=0.05)              # TP at the old stop: d over a 2d risk


def test_the_placebo_flip_trades_the_other_way_at_the_same_distances(tmp_path):
    # tools audit A-26: the random-direction placebo needs each signal traded the other way in the same R unit
    rnd = random.Random(11)
    prices, px = [1.1], 1.1
    for _ in range(15 * 1500):
        px += rnd.choice((-1, 1)) * 0.0001
        prices.append(round(px, 5))
    signals = {k: rnd.choice((7, 8)) for k in range(0, 1500, 40)}         # 10 h apart: trades rarely overlap
    grid = base_doc(stop_loss={"price": {"long": "close - 0.0011", "short": "close + 0.0011"}})
    fl = flip(grid, "bt@v1")
    assert fl["meta"]["id"] == "bt_flip" and fl["meta"]["lineage"]["origin"] == "placebo"
    assert fl["close"]["stop_loss"]["price"] == {"short": "(2 * close - (close - 0.0011))",
                                                 "long": "(2 * close - (close + 0.0011))"}
    assert fl["close"]["take_profit"] == {"r": 2} and fl["filters"] == {"short": ["volume >= 0"]}
    orig = _run(tmp_path, grid, "orig", _bars(prices, signals))
    other = _run(tmp_path, fl, "flip", _bars(prices, signals))
    # one position at a time: the flip exits at other times, so a few later signals differ (the job counts
    # them as unpaired); the signals both took are the same entries from the other side
    theirs = {t[0]: t for t in other["trade_log"]}
    both = [(a, theirs[a[0]]) for a in orig["trade_log"] if a[0] in theirs]
    assert orig["trades"] >= 20 and len(both) >= 0.9 * orig["trades"]
    for a, b in both:
        assert {a[2], b[2]} == {"long", "short"}                             # same entry, the other side
        assert -1.05 <= b[3] <= 2.05 and -1.05 <= a[3] <= 2.05                # the same R unit: stop 1R, target 2R
    assert flip(base_doc(trailing={"type": "atr", "mult": 2}), "bt@v1")["close"]["trailing"] == {"type": "atr", "mult": 2}
    with pytest.raises(InvertError, match="manage"):
        flip(base_doc(manage=[{"when": "close > 1", "stop": "low"}]), "bt@v1")
    with pytest.raises(InvertError, match="mirror_of"):
        flip({**base_doc(), "open": {"long": {"trigger": "volume == 7"}, "short": {"mirror_of": "long"}}}, "bt@v1")


def test_the_direction_placebo_tells_a_real_direction_from_a_coin():
    rnd = random.Random(3)
    edge = [(1.0 + rnd.gauss(0, 0.5), -1.0 + rnd.gauss(0, 0.5)) for _ in range(300)]    # the direction is right
    coin = [(x, y) for x, y in ((rnd.gauss(0, 1), rnd.gauss(0, 1)) for _ in range(300))]  # it doesn't matter
    a, b = direction_placebo(edge, 1000), direction_placebo(coin, 1000)
    assert a["n"] == 300 and a["p"] < 0.01 and a["real"] > a["p95"]
    assert b["p"] > 0.05 and abs(b["median"] - (b["real"] + b["flipped"]) / 2) < 0.1
    assert direction_placebo(edge, 1000) == a                                  # seeded: the same answer twice
    assert direction_placebo([], 500)["p"] is None


# ---------------- the gate and the count ----------------
def _days(rs):
    return [(f"2026-{1 + i // 28 % 12:02d}-{1 + i % 28:02d}T12:00:00", r) for i, r in enumerate(rs)]


def test_the_gate_refuses_a_loser_whose_loss_is_mostly_costs_and_passes_a_strong_one():
    rnd = random.Random(3)
    g = gate("screen.invert", ROOT)
    weak = Sample.trades(_days([rnd.gauss(-0.25, 1.0) for _ in range(400)]))     # E ≈ -0.25, costs 0.2 a trade
    v = g.test(weak, cost_r=0.20, record=False)
    assert not v and "flip" in v.why
    strong = Sample.trades(_days([rnd.gauss(-0.6, 1.0) for _ in range(400)]))
    v = g.test(strong, cost_r=0.10, record=False)
    assert v and v.num["flip_r"] > 0.05
    assert not g.test(strong, record=False)                                      # costs unknown: no
    few = Sample.trades(_days([-1.0] * 60))
    assert not g.test(few, cost_r=0.0, record=False)                             # 100 trades first


def test_the_ledger_counts_the_flip(tmp_path):
    root = lib_root(tmp_path)
    (root / "strategies/bt").mkdir()
    (root / "strategies/bt/v1.tsf.yaml").write_text(yaml.safe_dump(base_doc()), encoding="utf-8")
    led = Ledger(tmp_path / "data")
    write(root, "bt@v1", ledger=led)
    (row,) = led.pool("evolver:bt")
    assert row["subject"] == "invert:bt_inv@v1" and row["p"] is None and row["discovery"] is False


# ---------------- the analyzer's candidates ----------------
def test_the_analyzer_lists_a_clear_losers_flip(tmp_path):
    root = lib_root(tmp_path)
    (root / "strategies/bt").mkdir()
    (root / "strategies/bt/v1.tsf.yaml").write_text(yaml.safe_dump(base_doc()), encoding="utf-8")
    rnd = random.Random(5)
    log = [[t, t, "long", round(rnd.gauss(-0.6, 1.0), 3), "SL", None, None] for t, _ in _days(range(300))]
    cell = {"variant": "bt@v1", "period": "3Y", "symbol": "EURUSD", "tf": "M15", "trade_log": log, "cost_r": 0.08,
            "trade_fields": ["open", "exit", "side", "r", "exit_reason", "static_bracket_r", "no_manage_r"]}
    got = A.strategy_candidates(root, tmp_path / "data", [cell, {**cell, "period": "1Y", "trade_log": log[:50]}])
    assert [(c["variant"], c["period"], c["mode"]) for c in got] == [("bt@v1", "3Y", "as_is")]
    assert A.brief_line(got, []).startswith("INVERT  bt@v1 3Y n 300 E -0.")
    judged = []
    assert A.strategy_candidates(root, tmp_path / "data", [{**cell, "cost_r": None}], judged) == []   # an old cell
    assert judged[0]["cost_r"] is None and not judged[0]["passed"] and "costs per trade unknown" in judged[0]["why"]
    judged = []
    A.strategy_candidates(root, tmp_path / "data", [{**cell, "trade_log": [[t, t, "long", -0.1 if i % 2 else 0.05, "SL",
                                                                            None, None] for i, (t, _) in enumerate(_days(range(300)))]}], judged)
    (j,) = judged                                      # a weak loser: the gate stops at its interval, the flip is still shown
    assert not j["passed"] and j["flip_r"] == pytest.approx(-j["hi"] - 2 * 0.08)
    csv_text = A.judged_csv(judged)
    assert csv_text.splitlines()[0] == ",".join(A.INVERT_COLS) and csv_text.splitlines()[1].startswith("bt@v1,3Y,as_is,300,")
    assert A.brief_line([], []) == "INVERT  -"
    judged = []                                          # a 10Y column with one of two tracks isn't the version
    two = [cell, {**cell, "symbol": "GBPUSD"}, {**cell, "period": "10Y", "trade_log": log[:120]}]
    A.strategy_candidates(root, tmp_path / "data", two, judged)
    assert [(j["period"], j["n"]) for j in judged] == [("3Y", 600)]


def test_formations_pointing_the_other_way_are_listed_until_their_inverse_is_tested(tmp_path):
    from tradelab.formations.study import STUDY_V
    (tmp_path / "control").mkdir()
    shutil.copy(ROOT / "control" / "evidence.yaml", tmp_path / "control" / "evidence.yaml")
    (tmp_path / "formations").mkdir()
    base = {"formation": "1", "name": "x", "kind": "timing", "claim": {"direction": "with"}, "status": "rejected"}
    rows = {"opex": {"events": 143, "excess_atr": -0.987, "ci": [-1.653, -0.321]},           # the 90% interval
            "old": {"events": 143, "excess_atr": -0.987, "ci95": [-1.653, -0.321]},           # before 2026-09-30
            "flat": {"events": 5000, "excess_atr": 0.01, "ci": [-0.02, 0.04]},
            "done": {"events": 143, "excess_atr": -0.987, "ci": [-1.653, -0.321], "inverse": {"id": "done_inverse"}},
            "judged": {"events": 288, "excess_atr": -0.264, "ci": [-0.467, -0.061], "study_v": STUDY_V}}   # against: q too high
    for fid, res in rows.items():
        (tmp_path / "formations" / f"{fid}.yaml").write_text(yaml.safe_dump({**base, "id": fid, "results": res}))
    (tmp_path / "formations" / "done_inverse.yaml").write_text(yaml.safe_dump(
        {**base, "id": "done_inverse", "source": {"type": "inverted"}, "results": {**rows["opex"], "excess_atr": 0.987}}))
    got = A.formation_candidates(tmp_path, tmp_path / "data")
    assert [f["formation"] for f in got] == ["old", "opex"]                      # not flat, not done, no inverse file
    line = A.brief_line([], got)
    assert "formation opex (excess -0.99 ATR)" in line and "the Formationer judges them (and any inverse)" in line
    assert "strategy invert" not in line


def test_the_timing_placebo_tells_a_good_trigger_from_any_moment():
    # tools audit A-32: the version's trades against as many trades per track from its `anytime` twin
    import random
    rnd = random.Random(1)
    pool = {"X H4": [rnd.choice([-1.0, 2.0]) * 1.0 for _ in range(2000)]}         # any moment: ~+0.5R
    good = {"X H4": [2.0] * 80 + [-1.0] * 40}                                       # +1.0R: picks better moments
    same = {"X H4": pool["X H4"][:120]}                                             # moments like any other
    a, b = timing_placebo(good, pool, 500), timing_placebo(same, pool, 500)
    assert a["n"] == 120 and a["pool"] == 2000 and a["p"] < 0.01 and b["p"] > 0.05
    assert timing_placebo(good, pool, 500) == a                                     # seeded
    assert timing_placebo({"X H4": []}, pool, 300)["p"] is None
    small = timing_placebo({"X H4": [1.0] * 5}, {"X H4": [0.0, 2.0]}, 300)        # a pool smaller than the sample
    assert small["n"] == 5 and small["p"] is not None
