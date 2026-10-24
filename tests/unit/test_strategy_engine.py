"""The strategy engine core (README Phase 1 step 3, TSF 1.1 decisions in TODO.md): expressions,
indicators, tracks, stages, examples, mirror test, management invariants, rounding."""
import copy
import math
from pathlib import Path

import numpy as np
import pytest
import yaml

from tradelab.strategy import Position, Track
from tradelab.strategy import indicators as I
from tradelab.strategy import synthetic
from tradelab.strategy.expr import Env, ExprError, Scope, compile_expr, evaluate
from tradelab.strategy.manage import better_sl, round_price, rr_at_least, tp_allowed
from tradelab.strategy.mirror import mirror_data, mirror_test, reference
from tradelab.strategy.series import BarSeries
from tradelab.strategy.spec import SpecError, load, track_doc
from tradelab.strategy.validate import validate_file, validate_paths

ROOT = Path(__file__).resolve().parents[2]


def env_of(**series):
    n = len(next(iter(series.values())))
    return Env({k: np.asarray(v, dtype=np.float64) for k, v in series.items()}, n)


def run(text, scope=None, **series):
    scope = scope or Scope(series=set(series), params={"k": 2, "t": "10:00"})
    return evaluate(compile_expr(text, scope), env_of(**series))


# ---------------- expressions ----------------
def test_expressions_are_float64_with_three_valued_logic():
    r = run("a > b and not c", a=[1, 2, np.nan, 3], b=[0, 3, 0, 1], c=[0, 0, 0, 1])
    assert r.dtype == np.float64
    assert r[0] == 1.0 and r[1] == 0.0 and math.isnan(r[2]) and r[3] == 0.0
    assert math.isnan(run("not a", a=[np.nan])[0])                           # not unknown stays unknown
    assert run("a / b", a=[1.0, 1.0], b=[0.0, 2.0]).tolist()[1] == 0.5
    assert math.isnan(run("a / b", a=[1.0], b=[0.0])[0])                     # no ZeroDivisionError, no inf


def test_lookback_crosses_params_and_functions():
    r = run("cross_above(a, $k)", a=[1, 3, 3, 1, 5])
    assert r.tolist() == [0.0, 1.0, 0.0, 0.0, 1.0]                            # bar 0: false and unknown = false
    assert run("a[2]", a=[1, 2, 3, 4]).tolist()[2:] == [1.0, 2.0]
    assert run("highest(a, 3)", a=[1, 5, 2, 0])[3] == 5.0
    assert run("bars_since(a > 2)", a=[3, 1, 1, 4, 1]).tolist() == [0, 1, 2, 0, 1]
    assert run("between(a, 1, 2)", a=[0, 1, 2, 3]).tolist() == [0, 1, 1, 0]
    assert run("max(a, 2, 1)", a=[1, 3]).tolist() == [2, 3]
    assert run("rising(a, 2)", a=[1, 2, 3, 2]).tolist()[2:] == [1.0, 0.0]


def test_condition_trees():
    scope = Scope(series={"a", "b"})
    tree = {"all": ["a > 0", {"any": ["b > 5", {"not": "b > 1"}]}]}
    node = compile_expr(tree, scope)
    assert evaluate(node, env_of(a=[1, 1, 1, 0], b=[6, 3, 0, 0])).tolist() == [1, 0, 1, 0]


@pytest.mark.parametrize("bad, why", [
    ("__import__('os')", "unknown function"),
    ("close.__class__", "only indicator outputs"),
    ("open(1)", "unknown function"),
    ("[x for x in close]", "isn't allowed"),
    ("close ** 2", "isn't allowed"),
    ("close[-1]", "lookback"),
    ("adx > 20", "several outputs"),
    ("$nope > 1", "unknown parameter"),
    ("open_r > 1", "close rules"),
    ("cross_above(close, open_r)", "state"),
    ("close > 'x'", "text"),
    ("time_in(9, 10)", "time"),
])
def test_the_compiler_rejects_anything_outside_the_allow_list(bad, why):
    scope = Scope(series={"close", "adx.adx"}, multi={"adx": ["adx", "plus_di", "minus_di"]},
                  state={"position"} | ({"open_r"} if "cross_above" in bad else set()))
    with pytest.raises(ExprError, match=why):
        compile_expr(bad, scope)


def test_state_values_are_evaluated_per_bar_and_cached_parts_once():
    scope = Scope(series={"close", "ema"}, state={"position", "open_r", "entry_price"})
    node = compile_expr("open_r >= 1 and close < ema", scope)
    assert not node.static
    env = env_of(close=[1, 2, 3], ema=[2, 2, 2])
    assert node.at(env, 0, {"open_r": 1.5}) == 1.0 and node.at(env, 2, {"open_r": 1.5}) == 0.0
    assert node.at(env, 0, {"open_r": 0.5}) == 0.0
    with pytest.raises(ExprError):
        evaluate(node, env)


# ---------------- indicators ----------------
def bars(n=600, seed=3, tf="M5", symbol="EURUSD"):
    return synthetic.resample(synthetic.m1(symbol, days=max(3, n * 5 // 1440 + 2), seed=seed), tf)


def test_indicator_reference_values():
    x = np.array([1.0, 2, 3, 4, 5, 6])
    s = BarSeries.from_arrays("M5", np.arange(6) * 300, x, x, x, x)
    assert np.allclose(I.sma(s, length=3)["value"][2:], [2, 3, 4, 5])
    e = I.ema(s, length=3)["value"]
    assert e[2] == 2.0 and e[3] == 3.0                                        # seeded with the SMA, alpha 0.5
    assert I.rsi(s, length=3)["value"][3] == 100.0                            # only gains
    w = I.wma(s, length=3)["value"]
    assert w[2] == pytest.approx((1 + 4 + 9) / 6)


def test_chop_pgo_and_aroon_worked_examples():
    h, l, c = np.array([2.0, 3, 3]), np.array([1.0, 2, 1]), np.array([1.5, 2.5, 2])
    s = BarSeries.from_arrays("H1", np.arange(3) * 3600, c, h, l, c)                  # true ranges 1, 1.5, 2
    ch = I.chop(s, length=2)["value"]
    assert np.isnan(ch[0])
    assert ch[1] == pytest.approx(100 * np.log10(2.5 / 2) / np.log10(2))             # sum TR 2.5, range 3 - 1
    assert ch[2] == pytest.approx(100 * np.log10(3.5 / 2) / np.log10(2))
    ar = I.aroon(s, length=2)
    assert ar["up"][2] == 100.0 and ar["down"][2] == 100.0 and ar["osc"][2] == 0.0      # ties: the latest bar
    assert np.isnan(ar["up"][:2]).all()
    x = np.arange(10, dtype=np.float64)                                               # up 1 a bar, every bar 2 tall
    s = BarSeries.from_arrays("H1", np.arange(10) * 3600, x, x + 1, x - 1, x)
    p = I.pgo(s, length=3)["value"]
    assert np.isnan(p[:4]).all() and np.allclose(p[4:], 0.5)                         # (n - 1) / 2 above its SMA, ATR 2
    assert np.allclose(I.kama(s, length=3)["er"][3:], 1.0)                           # a straight line: fully efficient
    assert np.allclose(I.willr(s, length=3)["value"][2:], -100 / 4)                  # 1 below a 4-wide range's top
    flat = BarSeries.from_arrays("H1", np.arange(5) * 3600, *[np.ones(5)] * 4)
    assert np.isnan(I.chop(flat, length=2)["value"]).all()                            # no range: unknown
    assert np.all(I.willr(flat, length=2)["value"][1:] == -50.0)
    with pytest.raises(ValueError):
        I.chop(flat, length=1)


@pytest.mark.parametrize("fn", sorted(I.LIBRARY))
def test_no_indicator_looks_ahead(fn):
    s = bars(900)
    args = {"session_range": {"start": "08:00", "end": "10:00"}, "price_at": {"time": "10:00", "day_offset": -1},
            "vwap": {"anchor": "00:00"}, "tod_mean": {"days": 2}, "shape": {"centroid": [1.0, 0.5, 0.2, 0.0]}}.get(fn, {})
    full = I.LIBRARY[fn][0](s, **args)
    cut = 500
    part = I.LIBRARY[fn][0](s.slice(cut), **args)
    for out, v in full.items():
        assert v.dtype == np.float64, out
        np.testing.assert_array_equal(v[:cut], part[out], err_msg=f"{fn}.{out} changed when later bars were added")


def test_tod_mean_averages_the_same_minute_on_earlier_days_only():
    day = 288                                                                  # M5 bars a day
    vol = np.arange(4 * day, dtype=np.float64)
    s = BarSeries.from_arrays("M5", np.arange(4 * day) * 300, vol, vol, vol, vol, volume=vol)
    v = I.tod_mean(s, days=2)["value"]
    assert np.isnan(v[: 2 * day]).all()                                        # two earlier days needed
    assert v[2 * day + 7] == (vol[7] + vol[day + 7]) / 2                       # days 1 and 2 at 00:35, not today
    assert v[3 * day + 7] == (vol[day + 7] + vol[2 * day + 7]) / 2             # the window rolls


def test_context_timeframes_use_only_closed_bars():
    doc = load(ROOT / "strategies/archive/london_breakout/v1.tsf.yaml")
    base = synthetic.m1("EURUSD", days=20)
    data = {tf: synthetic.resample(base, tf) for tf in ("M5", "M15", "H1", "D1")}
    tr = Track(doc, "EURUSD", "M5")
    tr.prepare(data)
    h1 = data["H1"]
    m5 = data["M5"]
    ema_h1 = tr.env.series["ema_h1"]
    full_h1 = I.ema(h1, length=200)["value"]
    for i in range(3000, 3100):
        t = m5.close_time[i]
        j = np.searchsorted(h1.close_time, t, side="right") - 1
        assert h1.close_time[j] <= t
        assert ema_h1[i] == full_h1[j] or (math.isnan(ema_h1[i]) and math.isnan(full_h1[j]))


def test_a_lookback_on_a_context_value_steps_back_on_its_own_timeframe():
    ind = {**load(ROOT / "strategies/archive/london_breakout/v1.tsf.yaml")["indicators"], "e4": {"fn": "ema", "length": 5, "tf": "H4"}}
    doc = mini(**{"market.context_timeframes": ["H1", "D1", "H4"], "indicators": ind})
    base = synthetic.m1("EURUSD", days=20)
    data = {tf: synthetic.resample(base, tf) for tf in ("M5", "H1", "H4", "D1")}
    tr = Track(doc, "EURUSD", "M5")
    tr.prepare(data)
    h4, m5 = data["H4"], data["M5"]
    full = I.ema(h4, length=5)["value"]
    nodes = [tr._c("e4[1]", "t"), tr._c("e4 > e4[1]", "t")]                  # kept alive: the env caches by id(node)
    back, rising = (n.cached(tr.env) for n in nodes)
    for i in range(2000, 2300):
        j = np.searchsorted(h4.close_time, m5.close_time[i], side="right") - 1
        assert back[i] == full[j - 1]                                          # the H4 bar before, not the M5 bar before
    assert np.nansum(rising) > 0.3 * np.sum(~np.isnan(rising))               # was true on 1 bar in 48 (A-19)
    with pytest.raises(SpecError, match="lookback over another timeframe"):
        tr._c("(e4 - close)[1]", "t")


def test_the_trading_day_leaves_no_sunday_stub_and_yesterday_on_monday_is_friday(tmp_path):
    """I-003 / A-06 / A-18 on synthetic FX data with the real week (Sunday 17:00 NY -> Friday 17:00 NY)."""
    from tradelab.symbols import trading_day
    data = synthetic.data_for("EURUSD", ("M30", "D1"), days=21)
    m30, d1 = data["M30"], data["D1"]
    ny = m30.close_local("America/New_York")
    assert ((ny.weekday == 6) & (ny.minute > 17 * 60)).any() and not (ny.weekday == 5).any()   # Sunday evening, no Saturday
    hours = np.diff(d1.time) / 3600
    assert set(np.round(hours).tolist()) <= {24.0, 71.0, 72.0, 73.0}         # whole days; Fri -> Mon (DST weekends +-1 h)
    assert d1.close_local("America/New_York").minute.tolist() == [17 * 60] * len(d1)
    # prev_day without a rollover follows the trading day: on Monday it is Friday's candle
    doc = mini(**{"indicators": {**load(ROOT / "strategies/archive/london_breakout/v1.tsf.yaml")["indicators"],
                                 "pd": {"fn": "prev_day"}}})
    tr = Track(doc, "EURUSD", "M30")
    tr.prepare({**synthetic.data_for("EURUSD", ("M5", "M30", "H1"), days=21), "D1": d1})
    lt = tr.main.close_local("America/New_York")
    d1_ny = d1.close_local("America/New_York")
    checked = 0
    for mon in [i for i in range(len(tr.main)) if lt.weekday[i] == 0 and lt.minute[i] == 10 * 60]:
        fris = [j for j in range(len(d1)) if d1.close_time[j] <= tr.main.close_time[mon] and d1_ny.weekday[j] == 4]
        if fris:                                                              # the first Monday of the data has no Friday
            assert tr.env.series["pd.high"][mon] == d1.high[fris[-1]] and tr.env.series["pd.low"][mon] == d1.low[fris[-1]]
            checked += 1
    assert checked >= 2
    # price_at one trading day back on a Monday is Friday's 16:00 close (the Sunday evening doesn't count)
    pc = I.price_at(m30, time="16:00", day_offset=-1, timezone="America/New_York")["value"]
    mondays = [i for i in range(len(m30)) if ny.weekday[i] == 0 and ny.minute[i] == 10 * 60]
    for mon30 in mondays[1:]:
        fri16 = max(i for i in range(mon30) if ny.weekday[i] == 4 and ny.minute[i] == 16 * 60)
        assert pc[mon30] == m30.close[fri16]
    assert len(mondays) >= 3
    # the rule can be overridden per symbol in control/symbols.yaml
    (tmp_path / "control").mkdir()
    (tmp_path / "control/symbols.yaml").write_text("trading_day: {default: {close: '16:00', timezone: Europe/London}}\n")
    assert trading_day("EURUSD", tmp_path) == (16 * 60, "Europe/London") and trading_day("BTCUSD", tmp_path) == (0, "UTC")
    assert trading_day("EURUSD", ROOT) == (17 * 60, "America/New_York")


# ---------------- the library ----------------
def test_the_whole_library_validates():
    reports = validate_paths([ROOT / "strategies"])
    assert len(reports) >= 3                     # the live library (failed families sit in archive/)
    bad = {r.strategy: [str(i) for i in r.errors] for r in reports if not r.ok}
    assert not bad, bad


def mini(**changes):
    doc = load(ROOT / "strategies/archive/london_breakout/v1.tsf.yaml")
    doc = copy.deepcopy(doc)
    for path, v in changes.items():
        d = doc
        keys = path.split(".")
        for k in keys[:-1]:
            d = d.setdefault(k, {})
        if v is None:
            d.pop(keys[-1], None)
        else:
            d[keys[-1]] = v
    return doc


def write(tmp_path, doc, name="london_breakout"):
    p = tmp_path / "strategies" / name / f"v{doc['meta']['version']}.tsf.yaml"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(yaml.safe_dump(doc, sort_keys=False), encoding="utf-8")
    return p


def codes(tmp_path, doc, **kw):
    return {i.code for i in validate_file(write(tmp_path, doc), root=ROOT, **kw).issues}


@pytest.mark.parametrize("change, code", [
    ({"close.stop_loss": None}, "E_NO_SL"),
    ({"evolution.tune.nope": {"min": 1, "max": 2, "step": 1}}, "E_TUNE_NOT_PARAM"),
    ({"session.flatten": None}, "E_HOLD_FOREVER"),
    ({"filters": ["close >> 1"]}, "E_EXPR"),
    ({"filters": ["unknown_thing > 1"]}, "E_EXPR"),
    ({"meta.description": "no scope line"}, "E_SCOPE"),
    ({"market.symbols": ["EURUSD", "FOOBAR"]}, "E_SYMBOL_MAP"),
    ({"indicators.x": {"fn": "session_range", "start": "00:00", "end": "07:07"}}, "E_TF_TIME"),
    ({"legs": [{"symbol": "EURUSD"}]}, "E_NOT_SUPPORTED"),
    ({"tsf": "1.1", "indicators.m": {"fn": "model", "path": "x.onnx"}}, "E_NOT_SUPPORTED"),
    ({"tsf": "1.1", "evaluation": {"entries": {"every": "30s"}}}, "E_NOT_SUPPORTED"),
    ({"evaluation": {"entries": "on_bar_close"}}, "E_SCHEMA"),                 # 1.1 key in a 1.0 file
    ({"python": "def broken(:\n  pass"}, "E_PY_SYNTAX"),
    ({"indicators.ema_h1": {"fn": "ema", "length": 200, "tf": "M1"}}, "E_TF_ORDER"),
])
def test_validation_codes(tmp_path, change, code):
    assert code in codes(tmp_path, mini(**change))


@pytest.mark.parametrize("key", ["breakeven", "exit", "target", "same_candle"])
def test_unknown_close_key_is_refused(tmp_path, key):
    """A close: key the engine never reads would be ignored and the backtest would run another strategy."""
    rep = validate_file(write(tmp_path, mini(**{f"close.{key}": {"at_r": 1.0}})), root=ROOT)
    bad = [i for i in rep.errors if i.path == f"close.{key}"]
    assert bad and bad[0].code == "E_SCHEMA"
    assert ("did you mean" in bad[0].message) == (key != "same_candle")


def test_known_close_keys_pass(tmp_path):
    assert "E_SCHEMA" not in codes(tmp_path, mini(**{"close.break_even": {"at_r": 1.0}}))


def test_python_block_is_never_run_without_permission(tmp_path):
    code = "import pathlib\npathlib.Path(r'%s').write_text('ran')\n\n@condition\ndef calm(ctx):\n    return True\n" % (tmp_path / "ran.txt")
    doc = mini(python=code, filters=["py.calm()"])
    rep = validate_file(write(tmp_path, doc), root=ROOT)
    assert rep.ok and any(i.code == "N_PYTHON" for i in rep.issues) and not (tmp_path / "ran.txt").exists()
    rep = validate_file(write(tmp_path, doc), root=ROOT, run_python=True)
    assert rep.ok and (tmp_path / "ran.txt").exists()


# ---------------- TSF 1.1: stages, states, examples ----------------
STAGED = """
tsf: "1.1"
meta:
  id: staged
  version: 1
  scope: {type: general}
  description: "[GENERAL] Works on: EURUSD."
market: {symbols: [EURUSD], timeframes: [M15], context_timeframes: [H1]}
session: {timezone: UTC, flatten: {at: "21:00", before_weekend: true}}
params: {rr: 1.5, rsi_hot: 70}
indicators:
  atr: {fn: atr, length: 14}
  rsi: {fn: rsi, length: 14, tfs: [M15, H1]}
  ema: {fn: ema, length: 50, tfs: [M15, H1]}
states:
  bias:
    long: close > ema@H1
    short: close < ema@H1
open:
  long:
    stages:
      - {name: trend, when: bias == long}
      - name: quality
        score:
          - {when: "rsi@H1 > $rsi_hot", points: -3}
          - {when: rsi > 50, points: 2, elif: {when: rsi > 40, points: 1}, else: -1}
          - {when: close > ema, points: 1}
        grades: {GOOD: 3, OK: 1}
        require: OK
      - name: timing
        score:
          - {when: close > open, points: 1}
        grades: {READY: 1}
        require: "READY or quality >= GOOD"
  short: {mirror_of: long}
close:
  stop_loss: {atr: 1.5}
  take_profit: {r: $rr}
  manage:
    - {name: lock, when: open_r >= 1.5, set_sl: {r: 1.0}}
    - {name: shrink, when: open_r >= 0.5, set_tp: {atr: 0.5}, only: tighten}
examples:
  - name: against_the_bias
    given: {close: 1.0, ema: {H1: 1.2}}
    expect: {long: {rejected_at: trend}}
  - name: hot_higher_timeframe
    given: {close: 1.3, open: 1.2, ema: {M15: 1.0, H1: 1.1}, rsi: 55, "rsi@H1": 80}
    expect: {long: {rejected_at: quality}}
  - name: textbook
    given: {close: 1.3, open: 1.2, ema: {M15: 1.0, H1: 1.1}, rsi: 55, "rsi@H1": 60}
    expect: {long: signal}
"""


def staged_doc():
    doc = yaml.safe_load(STAGED)
    doc["indicators"]["ema"] = {"fn": "ema", "length": 50, "tfs": ["M15", "H1"]}
    return doc


def test_staged_strategy_validates_and_runs_its_examples(tmp_path):
    doc = staged_doc()
    rep = validate_file(write(tmp_path, doc, "staged"), root=ROOT)
    assert rep.ok, [str(i) for i in rep.issues]
    doc["examples"][2]["expect"] = {"long": {"rejected_at": "timing"}}
    rep = validate_file(write(tmp_path, doc, "staged"), root=ROOT)
    assert [i.code for i in rep.errors] == ["E_EXAMPLE"] and "expected long rejected at timing, got signal" in rep.errors[0].message


def test_stages_journal_the_first_failing_stage_and_grades():
    tr = Track(staged_doc(), "EURUSD", "M15", digits=5)
    tr.prepare(synthetic.data_for("EURUSD", tr.needed_tfs(), days=30))
    ds = tr.scan()
    assert ds and {d.code for d in ds if d.outcome == "rejected"} <= {"quality", "timing", "MAX_PER_DAY"}
    sig = next(d for d in ds if d.outcome == "signal")
    assert sig.stages["quality"]["grade"] in ("GOOD", "OK") and sig.stages["trend"]["passed"]
    assert {d.side for d in ds if d.outcome == "signal"} == {"long", "short"}     # short = the mirror of long
    for d in ds:
        if d.signal:
            s = d.signal
            assert (s.sl < s.entry < s.tp) if s.side == "long" else (s.tp < s.entry < s.sl)


def test_mirror_of_short_is_exactly_the_mirrored_long():
    doc = staged_doc()
    data = synthetic.data_for("EURUSD", ("M15", "H1"), days=30)
    res = mirror_test(doc, "EURUSD", "M15", data)
    assert res.compared > 20 and res.ok


def test_mirror_test_catches_an_asymmetric_rule():
    doc = load(ROOT / "strategies/archive/london_breakout/v1.tsf.yaml")
    data = synthetic.data_for("EURUSD", ("M5", "H1", "D1"), days=40)
    assert mirror_test(doc, "EURUSD", "M5", data).ok
    bad = copy.deepcopy(doc)
    bad["open"]["short"]["trigger"] = "cross_below(close, asia.low)"            # no buffer on the short side
    bad["params"]["buffer_atr"] = 0.3
    assert not mirror_test(bad, "EURUSD", "M5", data).ok


def test_indicators_are_symmetric_under_mirroring():
    s = bars(800, tf="M15")
    ref = reference(s)
    m = mirror_data({"M15": s}, ref)["M15"]
    np.testing.assert_allclose(I.rsi(m)["value"], 100 - I.rsi(s)["value"], atol=1e-9)
    np.testing.assert_allclose(I.atr(m)["value"], I.atr(s)["value"], atol=1e-9)
    np.testing.assert_allclose(I.ema(m, length=20)["value"], 2 * ref - I.ema(s, length=20)["value"], atol=1e-9)
    np.testing.assert_array_equal(I.supertrend(m)["dir"][50:], -I.supertrend(s)["dir"][50:])
    np.testing.assert_allclose(I.stc(m)["value"][120:], 100 - I.stc(s)["value"][120:], atol=1e-6)


def _series(prices, tf="M15"):
    x = np.asarray(prices, dtype=np.float64)
    return BarSeries.from_arrays(tf, 1_700_000_000 + np.arange(len(x)) * 900, x, x + 0.05, x - 0.05, x)


def test_sr_levels_find_a_range_its_touches_and_age():
    wave = np.concatenate([np.linspace(100, 110, 11), np.linspace(109, 101, 9)])     # 100..110..100, 20 bars a cycle
    s = _series(np.tile(wave, 12))
    lv = I.sr_levels(s, left=3, right=3, lookback=120, tol_atr=0.5)
    i = len(s) - 6                                                                     # mid-range, rising
    assert lv["support"][i] == pytest.approx(99.95) and lv["resistance"][i] == pytest.approx(110.05)
    assert lv["support_touches"][i] == lv["resistance_touches"][i] == 6               # 120 bars = 6 cycles
    assert 100 <= lv["support_age"][i] <= 120 and lv["count"][i] == 2
    assert np.isnan(lv["support"][:120 + 3 - 1]).all()                                # no whole window yet
    many = I.sr_levels(s, left=3, right=3, lookback=120, tol_atr=0.5, min_touches=7)
    assert np.isnan(many["support"][i]) and many["count"][i] == 0                      # nothing touched 7 times


def test_structure_follows_breaks_of_swing_points():
    up = np.concatenate([np.linspace(100 + 4 * k, 106 + 4 * k, 7)[:-1].tolist() + np.linspace(106 + 4 * k, 104 + 4 * k, 3)[:-1].tolist()
                         for k in range(8)])                                           # higher highs, higher lows
    down = up[-1] - (up - up[0])                                                        # then the mirror image down
    st = I.structure(_series(np.concatenate([up, down])), swing=2)
    n = len(up)
    assert st["dir"][n - 1] == 1 and st["swing"][n - 1] == 1 and (st["bos"][:n] == 1).sum() >= 5
    assert st["dir"][-1] == -1 and st["swing"][-1] == -1 and (st["bos"][n:] == -1).sum() >= 5
    turn = n + np.flatnonzero(st["bos"][n:] == -1)[0]
    assert st["bars"][turn] == 0 and st["bars"][-1] == len(st["dir"]) - 1 - turn       # bars since it turned
    assert st["last_low"][n - 1] < st["last_high"][n - 1] < up.max()


@pytest.mark.parametrize("fn,args", [("sr_levels", {"lookback": 200}), ("structure", {"swing": 4})])
def test_levels_and_structure_are_mirrored_and_start_free_after_their_warm_up(fn, args):
    for sym, seed in (("EURUSD", 5), ("XAUUSD", 2), ("NAS100", 1)):                   # prices on a tick grid: ties
        s = bars(4000, seed=seed, tf="M15", symbol=sym)
        ref = reference(s)
        a, b = I.LIBRARY[fn][0](s, **args), I.LIBRARY[fn][0](mirror_data({"M15": s}, ref)["M15"], **args)
        if fn == "sr_levels":
            np.testing.assert_allclose(b["support"], 2 * ref - a["resistance"], rtol=0, atol=1e-9 * ref)
            for x, y in (("support_touches", "resistance_touches"), ("resistance_age", "support_age"), ("count", "count")):
                np.testing.assert_array_equal(b[x], a[y])
        else:
            for o in ("dir", "bos", "swing"):
                np.testing.assert_array_equal(b[o], -a[o])
            np.testing.assert_allclose(b["last_high"], 2 * ref - a["last_low"], rtol=0, atol=1e-9 * ref)
        off, w = 1000, I.WARMUP_BARS[fn](args)
        tail = BarSeries.from_arrays("M15", s.time[off:], s.open[off:], s.high[off:], s.low[off:], s.close[off:])
        late = I.LIBRARY[fn][0](tail, **args)
        for o in a:
            np.testing.assert_array_equal(late[o][w:], a[o][off + w:], err_msg=f"{fn}.{o} depends on where the data starts")


def test_td_counts_a_setup_then_its_countdown_and_is_mirrored():
    x = 100.0 - np.arange(30, dtype=np.float64)                                    # every close below the one 4 back
    s = BarSeries.from_arrays("H1", np.arange(30) * 3600, x, x, x, x)
    td = I.td(s)
    assert np.isnan(td["setup"][:4]).all() and td["buy_setup"][4:13].tolist() == list(range(1, 10))
    assert td["setup"][12] == -9 and (td["sell_setup"][4:] == 0).all()
    assert td["buy_countdown"][11] == 0 and td["buy_countdown"][12] == 1          # it starts on the 9th bar
    assert td["buy_countdown"][24] == 13 and td["buy_countdown"][25] == 0         # done at 13, then over
    assert td["buy_setup"][21] == 18                                              # no restart: the same setup runs on
    m = I.td(mirror_data({"H1": s}, reference(s))["H1"])
    for a, b in (("sell_setup", "buy_setup"), ("sell_countdown", "buy_countdown")):
        np.testing.assert_array_equal(m[a], td[b])
    np.testing.assert_array_equal(m["setup"], -td["setup"])


def test_td_an_opposite_setup_cancels_the_countdown():
    x = np.concatenate([100.0 - np.arange(14), 87.0 + np.arange(1, 12)])          # down 9+, then up 9+
    s = BarSeries.from_arrays("H1", np.arange(len(x)) * 3600, x, x, x, x)
    td = I.td(s)
    up9 = int(np.flatnonzero(td["sell_setup"] == 9)[0])
    assert td["buy_countdown"][13] > 0 and (td["buy_countdown"][up9:] == 0).all()


# ---------------- management invariants ----------------
def test_invariants_on_random_price_paths_both_sides():
    rng = np.random.default_rng(1)
    for _ in range(2000):
        entry = 100.0
        side = rng.choice(["long", "short"])
        sgn = 1 if side == "long" else -1
        sl = entry - sgn * rng.uniform(0.5, 2)
        tp = entry + sgn * rng.uniform(0.5, 4)
        price = entry + rng.normal(0, 1.5)
        new_sl, new_tp = price + rng.normal(0, 2), price + rng.normal(0, 2)
        if better_sl(side, sl, new_sl, price):
            assert sgn * (new_sl - sl) > 0 and sgn * (price - new_sl) > 0      # tighter, and still a stop
        for only in (None, "tighten", "extend"):
            if tp_allowed(side, entry, tp, new_tp, price, only=only):
                assert sgn * (new_tp - price) > 0 and sgn * (new_tp - entry) > 0   # ahead of price, profit side
                if only == "tighten":
                    assert sgn * (tp - new_tp) > 0
                if only == "extend":
                    assert sgn * (new_tp - tp) > 0


def test_manage_rules_obey_invariants_and_mirror():
    doc = staged_doc()
    tr = Track(doc, "EURUSD", "M15", digits=5)
    tr.prepare(synthetic.data_for("EURUSD", tr.needed_tfs(), days=30))
    i = 900
    price = float(tr.main.close[i])
    atr = float(tr.env.series["atr"][i])
    risk = atr
    for side, sgn in (("long", 1), ("short", -1)):
        entry = price - sgn * 2 * risk                                         # +2R: lock and shrink both fire
        pos = Position(side, entry, entry - sgn * risk, entry + sgn * 5 * risk, entry - sgn * risk, i - 10, float(tr.main.close_time[i - 10]))
        acts = {a.kind: a for a in tr.manage(i, pos)}
        assert acts["set_sl"].reason == "lock" and sgn * (acts["set_sl"].price - pos.sl) > 0 and sgn * (price - acts["set_sl"].price) > 0
        assert acts["set_tp"].reason == "shrink" and sgn * (acts["set_tp"].price - price) > 0 and sgn * (pos.tp - acts["set_tp"].price) > 0
        # losing trade: shrink must never put the target on the loss side
        entry2 = price + sgn * 0.2 * risk
        pos2 = Position(side, entry2, entry2 - sgn * risk, entry2 + sgn * 3 * risk, entry2 - sgn * risk, i - 5, float(tr.main.close_time[i - 5]))
        assert all(a.kind != "set_tp" for a in tr.manage(i, pos2))


def test_exits_flatten_time_and_signal():
    doc = load(ROOT / "strategies/archive/rsi2_reversion/v1.tsf.yaml")
    tr = Track(doc, "EURUSD", "M15", digits=5)
    tr.prepare(synthetic.data_for("EURUSD", tr.needed_tfs(), days=20))
    ny = tr.local
    i = next(k for k in range(200, len(tr.main)) if ny.minute[k] == 16 * 60 + 45 and ny.weekday[k] < 5)
    p = Position("long", 1.1, 1.09, None, 1.09, i - 2, float(tr.main.close_time[i - 2]))
    assert [a.reason for a in tr.manage(i, p)] == ["FLATTEN"]
    j = next(k for k in range(200, len(tr.main)) if ny.minute[k] == 10 * 60 and ny.weekday[k] < 5)
    old = Position("long", 1.1, 1.0, None, 1.0, j - 40, float(tr.main.close_time[j - 40]))    # 10h > time_exit 8h
    assert [a.reason for a in tr.manage(j, old)] == ["TIME"]


@pytest.mark.parametrize("family, tf, fires, not_yet", [
    ("rsi2_reversion", "M30", 16 * 60 + 30, 16 * 60),        # flatten.at 16:45 NY: the 16:30 close, not 17:00
    ("rsi2_reversion", "H1", 16 * 60, 15 * 60),
    ("ema_pullback", "H1", 16 * 60, 15 * 60),                # before_weekend only: Friday 16:45 NY -> the 16:00 close
    ("ema_pullback", "M15", 16 * 60 + 45, 16 * 60 + 30),
])
def test_a_cutoff_fires_on_the_last_bar_that_closes_before_it(family, tf, fires, not_yet):
    doc = load(ROOT / f"strategies/archive/{family}/v1.tsf.yaml")
    tr = Track(doc, "EURUSD", tf, digits=5)
    tr.prepare(synthetic.data_for("EURUSD", tr.needed_tfs(), days=20))
    ny = tr.main.close_local("America/New_York")
    for minute, want in ((fires, True), (not_yet, False)):
        i = next(k for k in range(50, len(tr.main)) if ny.weekday[k] == 4 and ny.minute[k] == minute)
        p = Position("long", 1.1, 1.0, None, 1.0, i - 1, float(tr.main.close_time[i - 1]))
        assert ("FLATTEN" in [a.reason for a in tr.manage(i, p)]) is want, (minute, want)


@pytest.mark.parametrize("symbol, fires, not_yet", [
    ("GER40", 15 * 60 + 45, 15 * 60 + 30),                  # its week ends at 16:00 New York: 15 minutes before
    ("XAUUSD", 16 * 60 + 45, 16 * 60 + 30),                 # not listed: 16:45
])
def test_the_weekend_cutoff_is_the_symbols_own(symbol, fires, not_yet, monkeypatch):
    from tradelab import symbols
    monkeypatch.setitem(symbols.WEEK_CLOSE_NY, "GER40", 16 * 60)
    assert symbols.weekend_cutoff("GER40") == 15 * 60 + 45 and symbols.weekend_cutoff("XAUUSD") == 16 * 60 + 45
    monkeypatch.setitem(symbols.WEEK_CLOSE_NY, "XNGUSD", 17 * 60 + 30)                # a later close keeps 16:45
    assert symbols.weekend_cutoff("XNGUSD") == 16 * 60 + 45
    doc = load(ROOT / "strategies/archive/ema_pullback/v1.tsf.yaml")                 # before_weekend, no flatten.at
    tr = Track(doc, symbol, "M15", digits=2)
    tr.prepare(synthetic.data_for(symbol, tr.needed_tfs(), days=20))
    ny = tr.main.close_local("America/New_York")
    for minute, want in ((fires, True), (not_yet, False)):
        i = next(k for k in range(50, len(tr.main)) if ny.weekday[k] == 4 and ny.minute[k] == minute)
        p = Position("long", 100.0, 90.0, None, 90.0, i - 1, float(tr.main.close_time[i - 1]))
        assert ("FLATTEN" in [a.reason for a in tr.manage(i, p)]) is want, (symbol, minute, want)


def test_the_mirror_test_counts_signals_on_their_own(monkeypatch):
    """1,000 rejections and 10 signals; 2 signals differ = 0.4% of all decisions (the old limit passed it), 20% of signals."""
    from types import SimpleNamespace as D
    from tradelab.strategy import engine
    doc = load(ROOT / "strategies/archive/london_breakout/v1.tsf.yaml")
    data = synthetic.data_for("EURUSD", ("M5", "H1", "D1"), days=10)
    rej = [D(i=i, side="long", outcome="rejected", code="F") for i in range(1000)]
    sig = [D(i=1000 + i, side="long", outcome="signal", code="") for i in range(10)]
    mirrored = rej + sig[:8] + [D(i=1008, side="long", outcome="rejected", code="F"), D(i=1009, side="long", outcome="rejected", code="F")]
    runs = iter([rej + sig, [D(i=d.i, side="short", outcome=d.outcome, code=d.code) for d in mirrored]])
    monkeypatch.setattr(engine.Track, "scan", lambda self, start=0: next(runs))
    res = mirror_test(doc, "EURUSD", "M5", data)
    assert res.signals == 10 and len(res.mismatches) / res.compared < 0.005 and not res.ok


# ---------------- rounding ----------------
def test_tp_rounds_away_from_entry_so_rr_never_shrinks():
    entry, sl = 1.10003, 1.09853
    raw_tp = entry + 1.5 * (entry - sl)
    tp = round_price(raw_tp, 5, "away_from_entry", entry)
    assert tp >= raw_tp - 1e-12 and rr_at_least(entry, sl, tp, 1.5)
    s_tp = round_price(entry - 1.5 * (sl - entry + 0.003), 5, "away_from_entry", entry)
    assert s_tp <= entry - 1.5 * (sl - entry + 0.003) + 1e-12
    assert round_price(1.234567, 5, "nearest_tick", 1.2) == 1.23457
    assert rr_at_least(1.0, 0.99, 1.0149999999, 1.5, tol=1e-6)               # the partner's 1.4999 case


def test_overrides_merge_in_order():
    doc = load(ROOT / "strategies/archive/pdh_pdl_sweep/v1.tsf.yaml")
    d = track_doc(doc, "US30", "M5")
    assert d["session"]["timezone"] == "America/New_York" and d["session"]["flatten"]["at"] == "15:55"
    assert track_doc(doc, "EURUSD", "M5")["session"]["timezone"] == "Europe/London"


def test_requirements_reject_a_track_without_enough_history():
    doc = staged_doc()
    doc["requirements"] = {"history_bars": {"H1": 5000}}
    tr = Track(doc, "EURUSD", "M15")
    from tradelab.strategy import InsufficientData
    with pytest.raises(InsufficientData):
        tr.prepare(synthetic.data_for("EURUSD", tr.needed_tfs(), days=10))


def test_bad_indicator_arguments_are_schema_errors():
    doc = mini(**{"indicators.atr": {"fn": "atr", "length": 0}})
    with pytest.raises(SpecError):
        Track(doc, "EURUSD", "M5").prepare(synthetic.data_for("EURUSD", ("M5", "H1", "D1"), days=5))


# ---------------- calendar functions (I-009) ----------------
def _cal_env(dates, tz="UTC"):
    """An env whose bars close at noon local time on each date (as the engine builds it from close_local)."""
    from tradelab.strategy.series import local_time
    from zoneinfo import ZoneInfo
    from datetime import datetime
    t = np.array([datetime.fromisoformat(d + "T12:00").replace(tzinfo=ZoneInfo(tz)).timestamp() for d in dates])
    lt = local_time(t, tz)
    return Env({"close": np.ones(len(t))}, len(t), minute=lt.minute, weekday=lt.weekday, day=lt.day)


def _cal(text, env):
    return evaluate(compile_expr(text, Scope(series={"close"})), env).tolist()


def test_calendar_functions_across_month_and_year_ends():
    env = _cal_env(["2026-01-29", "2026-01-30", "2026-01-31", "2026-02-02", "2025-12-31", "2024-02-29"])
    assert _cal("day_of_month()", env) == [29, 30, 31, 2, 31, 29]
    # Jan 2026: Thu 29 -> Fri 30 is the last weekday; Sat 31 is after it; Dec 31 2025 is a Wednesday (last weekday)
    assert _cal("trading_days_to_month_end()", env)[:3] == [1, 0, 0]
    assert _cal("trading_days_to_month_end()", env)[4:] == [0, 0]                  # a leap day that is the last weekday
    opex = _cal_env(["2026-09-18", "2026-09-11", "2026-09-25", "2026-10-16", "2026-10-30"])
    assert _cal("nth_weekday(3, fri)", opex) == [1, 0, 0, 1, 0]                 # third Fridays: Sep 18, Oct 16
    assert _cal("nth_weekday(-1, fri)", opex) == [0, 0, 1, 0, 1]                # last Fridays: Sep 25, Oct 30
    gotobi = _cal("day_of_month() == 5 or day_of_month() == 10 or trading_days_to_month_end() == 0",
                  _cal_env(["2026-03-05", "2026-03-06", "2026-03-10", "2026-03-31"], "Asia/Tokyo"))
    assert gotobi == [1, 0, 1, 1]
    for bad in ("nth_weekday(6, fri)", "nth_weekday(3, friday)", "day_of_month(1)"):
        with pytest.raises(ExprError):
            compile_expr(bad, Scope(series={"close"}))
    assert all(math.isnan(x) for x in _cal("day_of_month()", env_of(close=[1.0, 2.0])))   # no date known -> unknown


def test_hour_of_day_and_day_of_week_read_the_local_bar_close():
    # T-144: the time features an invented filter cuts on; noon in New York on a Monday and a Saturday
    env = _cal_env(["2026-10-12", "2026-10-17"], "America/New_York")
    assert _cal("hour_of_day()", env) == [12.0, 12.0] and _cal("day_of_week()", env) == [0, 5]
    assert _cal("hour_of_day() >= 12 and day_of_week() <= 4", env) == [1, 0]
    assert all(math.isnan(x) for x in _cal("hour_of_day() + day_of_week()", env_of(close=[1.0])))   # unknown
    with pytest.raises(ExprError):
        compile_expr("hour_of_day(1)", Scope(series={"close"}))


def test_month_of_year_is_the_local_calendar_month():
    env = _cal_env(["2026-01-29", "2026-02-02", "2025-12-31", "2024-02-29", "2026-10-09"])
    assert _cal("month_of_year()", env) == [1, 2, 12, 2, 10]
    assert _cal("month_of_year() == 1", env) == [1, 0, 0, 0, 0]
    assert all(math.isnan(x) for x in _cal("month_of_year()", env_of(close=[1.0, 2.0])))


def test_calendar_functions_use_the_local_date_of_the_bar_close():
    """23:30 New York on Jan 30 is already Jan 31 in UTC: the strategy's own time zone decides the day."""
    doc = mini(**{"session.timezone": "America/New_York"})
    tr = Track(doc, "EURUSD", "M5")
    tr.prepare(synthetic.data_for("EURUSD", tr.needed_tfs(), days=40))
    dom = tr._c("day_of_month()", "t")
    v = dom.cached(tr.env)
    ny = tr.main.close_local("America/New_York")
    utc = tr.main.close_local("UTC")
    i = next(k for k in range(len(tr.main)) if ny.day[k] != utc.day[k])
    assert v[i] == float(np.datetime64(int(ny.day[i]), "D").astype(object).day)


def test_a_reused_node_id_never_returns_stale_values():
    """Tools audit A-23: the env caches by id(node); a node freed and replaced by one with the same id must recompute."""
    env = env_of(a=[1.0, 2.0, 3.0])
    node = compile_expr("a * 2", Scope(series={"a"}))
    env.cache[id(node)] = (object(), np.array([9.0, 9.0, 9.0]))           # what a freed node with this id left behind
    assert node.cached(env).tolist() == [2.0, 4.0, 6.0]
    assert node.cached(env) is node.cached(env)                             # its own entry is reused


def test_stc_stays_in_0_100_and_swings_with_the_trend():
    s = bars(3000, tf="M5")
    v = I.stc(s)["value"]
    ok = v[~np.isnan(v)]
    assert len(ok) > 500 and ok.min() >= -1e-9 and ok.max() <= 100 + 1e-9
    assert ok.max() > 75 and ok.min() < 25


@pytest.mark.parametrize("stop", [{"price": 350}, {"price": "$lvl"}, {"price": {"long": 350}}])
def test_constant_price_stop_is_flagged(tmp_path, stop):
    """A stop `price:` that is a number is a fixed level, not a distance (ger40_four_ema_long v1: R meaningless)."""
    doc = mini(**{"close.stop_loss": stop, "params.lvl": 350})
    assert "W_PRICE_CONSTANT" in codes(tmp_path, doc)


def test_expression_price_stop_passes(tmp_path):
    assert "W_PRICE_CONSTANT" not in codes(tmp_path, mini(**{"close.stop_loss": {"price": {"long": "close - atr"}}}))
