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


@pytest.mark.parametrize("fn", sorted(I.LIBRARY))
def test_no_indicator_looks_ahead(fn):
    s = bars(900)
    args = {"session_range": {"start": "08:00", "end": "10:00"}, "price_at": {"time": "10:00", "day_offset": -1},
            "vwap": {"anchor": "00:00"}}.get(fn, {})
    full = I.LIBRARY[fn][0](s, **args)
    cut = 500
    part = I.LIBRARY[fn][0](s.slice(cut), **args)
    for out, v in full.items():
        assert v.dtype == np.float64, out
        np.testing.assert_array_equal(v[:cut], part[out], err_msg=f"{fn}.{out} changed when later bars were added")


def test_context_timeframes_use_only_closed_bars():
    doc = load(ROOT / "strategies/london_breakout/v1.tsf.yaml")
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


# ---------------- the library ----------------
def test_the_whole_library_validates():
    reports = validate_paths([ROOT / "strategies"])
    assert len(reports) >= 11
    bad = {r.strategy: [str(i) for i in r.errors] for r in reports if not r.ok}
    assert not bad, bad


def mini(**changes):
    doc = load(ROOT / "strategies/london_breakout/v1.tsf.yaml")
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
    doc = load(ROOT / "strategies/london_breakout/v1.tsf.yaml")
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
    doc = load(ROOT / "strategies/rsi2_reversion/v1.tsf.yaml")
    tr = Track(doc, "EURUSD", "M15", digits=5)
    tr.prepare(synthetic.data_for("EURUSD", tr.needed_tfs(), days=20))
    ny = tr.local
    i = next(k for k in range(200, len(tr.main)) if ny.minute[k] == 16 * 60 + 45 and ny.weekday[k] < 5)
    p = Position("long", 1.1, 1.09, None, 1.09, i - 2, float(tr.main.close_time[i - 2]))
    assert [a.reason for a in tr.manage(i, p)] == ["FLATTEN"]
    j = next(k for k in range(200, len(tr.main)) if ny.minute[k] == 10 * 60 and ny.weekday[k] < 5)
    old = Position("long", 1.1, 1.0, None, 1.0, j - 40, float(tr.main.close_time[j - 40]))    # 10h > time_exit 8h
    assert [a.reason for a in tr.manage(j, old)] == ["TIME"]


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
    doc = load(ROOT / "strategies/pdh_pdl_sweep/v1.tsf.yaml")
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
