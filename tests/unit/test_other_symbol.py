"""Another symbol's bars in a strategy (`close@XAGUSD`, an indicator's `symbol:`): the expression, the engine's
alignment, the warm-up plan, the backtest and the backfill, validate."""
import copy
import threading
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pytest
import yaml

from tradelab.backtest.engine import BackfillEngine
from tradelab.backtest.run import backtest
from tradelab.broker.base import Bar
from tradelab.market.bar_cache import BarCache
from tradelab.research.backfill import Backfill, Cell, load_plan, warmup_days, warmup_plan
from tradelab.strategy import synthetic
from tradelab.strategy.engine import InsufficientData, Track
from tradelab.strategy.expr import Compiler, Env, ExprError, Scope, evaluate, symbol_refs
from tradelab.strategy.series import BarSeries, data_key, split_key
from tradelab.strategy.spec import SpecError
from tradelab.strategy.validate import validate_file as validate

ROOT = Path(__file__).resolve().parents[2]
UTC = timezone.utc
DAYS = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]


def doc(trigger, **ind):
    return {"tsf": "1.1", "meta": {"id": "pair", "version": 1},
            "market": {"symbols": ["XAUUSD"], "timeframes": ["H1"]},
            "session": {"timezone": "UTC", "days": DAYS},
            "indicators": {"atr": {"fn": "atr", "length": 3}, **ind},
            "open": {"long": {"trigger": trigger}},
            "close": {"stop_loss": {"atr": 1.0}, "take_profit": {"r": 1.0}}}


def h1(times, closes):
    t = np.asarray(times, dtype=np.float64)
    c = np.asarray(closes, dtype=np.float64)
    return BarSeries.from_arrays("H1", t, c, c + 1, c - 1, c, np.arange(len(t), dtype=np.float64))


H = 3600.0
T0 = datetime(2026, 3, 2, tzinfo=UTC).timestamp()


# ---------------- keys and expressions ----------------
def test_data_keys_round_trip():
    assert data_key(None, "H1") == "H1" and data_key("XAGUSD", "H1") == "XAGUSD:H1"
    assert split_key("XAGUSD:H1") == ("XAGUSD", "H1") and split_key("D1") == (None, "D1")


def test_symbol_refs_finds_other_symbols_but_not_timeframes():
    d = doc("close / close@XAGUSD > 80 and ema@H4 > 0 and volume@M15 > 0", ema={"fn": "ema", "tf": "H4"})
    d["python"] = "x = 'close@NAS100'"
    assert symbol_refs(d) == {"XAGUSD"}


def test_a_symbol_field_compiles_to_its_key_and_an_unknown_one_is_an_error():
    env = Env({"close": np.array([2.0, 4.0]), "close@XAGUSD": np.array([1.0, 2.0])}, 2)
    node = Compiler(Scope(series={"close", "close@XAGUSD"})).compile("close / close@XAGUSD")
    assert node.names == {"close", "close@XAGUSD"} and evaluate(node, env).tolist() == [2.0, 2.0]
    with pytest.raises(ExprError, match="no bars of NAS100"):
        Compiler(Scope(series={"close"})).compile("close@NAS100 > 0")


def test_zscore_mean_and_stdev_over_an_expression():
    x = np.array([1.0, 2.0, 3.0, 4.0, np.nan, 6.0])
    env = Env({"x": x}, len(x))
    sc = Scope(series={"x"})
    z = evaluate(Compiler(sc).compile("zscore(x, 3)"), env)
    m = evaluate(Compiler(sc).compile("mean(x * 2, 3)"), env)
    sd = evaluate(Compiler(sc).compile("stdev(x, 3)"), env)
    assert np.isnan(z[:2]).all() and z[2] == pytest.approx(1.0 / np.std([1, 2, 3])) and np.isnan(z[4:]).all()
    assert m[3] == pytest.approx(6.0) and sd[3] == pytest.approx(np.std([2, 3, 4]))
    flat = Env({"x": np.ones(4)}, 4)
    assert evaluate(Compiler(sc).compile("zscore(x, 2)"), flat)[1:].tolist() == [0.0, 0.0, 0.0]


# ---------------- the engine ----------------
def test_the_other_symbols_value_is_its_bar_closed_at_this_close_else_unknown():
    t = Track(doc("close@XAGUSD > 0"), "XAUUSD", "H1")
    assert t.needed_tfs() == ["H1"] and t.needed_others() == ["XAGUSD:H1"]
    main = h1(T0 + H * np.arange(5), [10, 11, 12, 13, 14])
    other = h1(T0 + H * np.array([0, 1, 3]), [1, 2, 4])               # no bar at hours 2 and 4
    t.prepare({"H1": main, "XAGUSD:H1": other})
    v = t.env.series["close@XAGUSD"]
    assert v[[0, 1, 3]].tolist() == [1.0, 2.0, 4.0] and np.isnan(v[[2, 4]]).all()
    t2 = Track(doc("close@XAGUSD[1] > 0"), "XAUUSD", "H1")
    t2.prepare({"H1": main, "XAGUSD:H1": other})
    from tradelab.strategy.engine import _full
    lag = _full(t2.env, t2.sides["long"]["trigger"].kids[0])            # close@XAGUSD[1]: its own bar before
    assert np.isnan(lag[0]) and lag[1] == 1.0 and np.isnan(lag[2]) and lag[3] == 2.0


def test_an_indicator_on_another_symbol_and_no_history_yet():
    d = doc("ag > 0", ag={"fn": "sma", "length": 2, "symbol": "XAGUSD"})
    t = Track(d, "XAUUSD", "H1")
    assert t.needed_others() == ["XAGUSD:H1"]
    main = h1(T0 + H * np.arange(4), [10, 11, 12, 13])
    t.prepare({"H1": main, "XAGUSD:H1": h1(T0 + H * np.arange(4), [1, 3, 5, 7])})
    assert np.isnan(t.env.series["ag"][0]) and t.env.series["ag"][1:].tolist() == [2.0, 4.0, 6.0]
    t.prepare({"H1": main, "XAGUSD:H1": h1([], [])})                   # before XAGUSD's first bar: unknown
    assert np.isnan(t.env.series["ag"]).all() and t.scan() == []
    with pytest.raises(InsufficientData, match="XAGUSD:H1"):           # the Trader: no feed of other symbols yet
        t.prepare({"H1": main})


def test_the_own_symbol_is_not_another_and_a_mirror_is_refused():
    own = Track(doc("close@XAUUSD > 0"), "XAUUSD", "H1")
    assert own.needed_others() == []
    main = h1(T0 + H * np.arange(3), [10, 11, 12])
    own.prepare({"H1": main})
    assert own.env.series["close@XAUUSD"].tolist() == [10.0, 11.0, 12.0]
    d = doc("close@XAGUSD > 0")
    d["open"]["short"] = {"mirror_of": "long"}
    with pytest.raises(SpecError, match="mirror"):
        Track(d, "XAUUSD", "H1")


# ---------------- warm-up, loading ----------------
def test_the_warmup_plan_names_the_other_symbols_bars():
    d = doc("close@XAGUSD > 0", ag={"fn": "ema", "length": 20, "symbol": "XAGUSD", "tf": "D1"})
    plan = warmup_plan(d, "XAUUSD", "H1")
    assert plan["XAGUSD:D1"] == 200 and plan["XAGUSD:H1"] == plan["H1"] and "D1" not in plan
    assert warmup_days(plan) == warmup_days({"D1": 200})


def m1_bars(symbol, days, seed, start):
    s = synthetic.m1(symbol, days, seed, start=start)
    return [Bar(datetime.fromtimestamp(t, UTC), o, h, lo, c, v)
            for t, o, h, lo, c, v in zip(s.time, s.open, s.high, s.low, s.close, s.volume)]


class Source:
    """Each symbol's own M1 bars."""
    name = "fake"

    def __init__(self, by_symbol):
        self.by = by_symbol

    def fetch(self, symbol, tf, start, end):
        return [b for b in self.by.get(symbol, []) if start <= b.time < end]


def test_load_plan_reads_each_symbols_bars_under_its_key(tmp_path):
    start = datetime(2026, 1, 5, tzinfo=UTC)
    cache = BarCache(tmp_path / "bars", Source({"XAUUSD": m1_bars("XAUUSD", 10, 1, start),
                                                "XAGUSD": m1_bars("XAGUSD", 10, 2, start)}))
    a, b = datetime(2026, 1, 6, tzinfo=UTC), datetime(2026, 1, 9, tzinfo=UTC)
    cache.ensure("XAUUSD", "M1", a, b)
    cache.ensure("XAGUSD", "M1", a, b)
    got = load_plan(cache, "XAUUSD", ["H1", "XAGUSD:H1"], a, b)
    assert len(got["H1"]) == len(got["XAGUSD:H1"]) > 50
    assert got["XAGUSD:H1"][0][4] < 100 < got["H1"][0][4]                  # silver near 30, gold near 2400


# ---------------- the backtest and the backfill ----------------
def twin(tmp_path, other: bool, name="tw"):
    """Long on a close above the bar before's high: on gold's own bars, or on XAGUSD's."""
    sfx = "@XAGUSD" if other else ""
    d = doc(f"close{sfx} > high{sfx}[1]")
    d["meta"]["id"] = name
    p = tmp_path / "strategies" / name / "v1.tsf.yaml"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(yaml.safe_dump(d), encoding="utf-8")
    return p


@pytest.fixture
def same_bars(tmp_path):
    """XAGUSD's bars are gold's own: a rule on XAGUSD must trade exactly as the same rule on gold."""
    gold = m1_bars("XAUUSD", 30, 4, datetime(2026, 1, 5, tzinfo=UTC))
    return lambda: BarCache(tmp_path / "bars", Source({"XAUUSD": gold, "XAGUSD": copy.deepcopy(gold)}))


def test_a_rule_on_the_other_symbol_backtests_like_the_same_rule_on_its_own_bars(tmp_path, same_bars):
    a, b = datetime(2026, 1, 12, tzinfo=UTC), datetime(2026, 2, 3, tzinfo=UTC)
    own = backtest(twin(tmp_path, False), "XAUUSD", "H1", a, b, cache=same_bars())
    other = backtest(twin(tmp_path, True), "XAUUSD", "H1", a, b, cache=same_bars())
    assert own["trades"] >= 20 and other["trade_log"] == own["trade_log"]


def test_no_other_symbol_bars_means_no_trades_not_an_error(tmp_path):
    gold = m1_bars("XAUUSD", 20, 4, datetime(2026, 1, 5, tzinfo=UTC))
    cache = BarCache(tmp_path / "bars", Source({"XAUUSD": gold}))
    s = backtest(twin(tmp_path, True), "XAUUSD", "H1", datetime(2026, 1, 12, tzinfo=UTC),
                 datetime(2026, 1, 24, tzinfo=UTC), cache=cache)
    assert s["trades"] == 0


def test_the_backfill_cell_reads_the_other_symbol_too(tmp_path, same_bars):
    root = tmp_path
    now = datetime(2026, 9, 29, tzinfo=UTC)                  # 1Y = 2025-03 .. 2026-02; bars from 2026-01-05 on
    out = {}
    for other in (False, True):
        name = "tw_other" if other else "tw_own"
        twin(tmp_path, other, name)
        bf = Backfill(root, tmp_path / f"data_{name}", same_bars, BackfillEngine(root=ROOT),
                      results_dir=tmp_path / f"results_{name}")
        cell = Cell(name, 1, "XAUUSD", "H1", "1Y", f"strategies/{name}/v1.tsf.yaml")
        assert bf.run_cell(cell, threading.Event(), now=now) == "done", bf.state["cells"][cell.key].get("error")
        out[other] = bf.state["cells"][cell.key]["summary"]
    assert out[True]["trades"] == out[False]["trades"] > 0 and out[True]["r"] == out[False]["r"]


def test_the_formations_series_reads_the_other_symbol(tmp_path, same_bars):
    from tradelab.formations import data as fdata
    fdata.clear()
    cache = same_bars()
    a, b = datetime(2026, 1, 6, tzinfo=UTC), datetime(2026, 1, 20, tzinfo=UTC)
    for s in ("XAUUSD", "XAGUSD"):
        cache.ensure(s, "M1", a, b)
    got = fdata.series(cache, "XAUUSD", {"H1", "XAGUSD:H4"}, a, b)
    assert set(got) == {"H1", "XAGUSD:H4"} and got["XAGUSD:H4"].tf == "H4" and len(got["XAGUSD:H4"]) > 10
    fdata.clear()


# ---------------- validate ----------------
def test_validate_warns_that_the_trader_cant_trade_it_and_refuses_an_unknown_symbol(tmp_path):
    d = yaml.safe_load((ROOT / "strategies/xauusd_h4_donchian/v1.tsf.yaml").read_text(encoding="utf-8"))
    d["meta"].update(id="pair", lineage={"parent": None, "origin": "human", "changes": []})
    d["open"] = {"long": {"trigger": "zscore(close / close@XAGUSD, 20) < -1"}}
    p = tmp_path / "pair.tsf.yaml"
    p.write_text(yaml.safe_dump(d), encoding="utf-8")
    rep = validate(p, root=ROOT)
    assert not rep.errors and any(i.code == "W_OTHER_SYMBOL" for i in rep.issues)
    d["open"]["long"]["trigger"] = "close@NOSUCH > 0"
    p.write_text(yaml.safe_dump(d), encoding="utf-8")
    assert any(i.code == "E_SYMBOL_MAP" for i in validate(p, root=ROOT).errors)
