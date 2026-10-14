"""T-144: the climb's invented filters (evolver/features.py). The features are the engine's own numbers (a features
run records them at each signal), a cut becomes an optional filter in the engine's vocabulary that cuts exactly the
trades the proposer removed, and the proposer finds a planted bad corner and nothing in noise."""
import json
import random
from datetime import datetime, timedelta, timezone

import pytest
import yaml

from tradelab.backtest.engine import BackfillEngine
from tradelab.broker.base import Bar
from tradelab.evolver import features as F
from tradelab.evolver import variants as V
from tradelab.execution.costs import Costs
from tradelab.market.bar_cache import resample
from tradelab.research.backfill import warmup_plan
from tradelab.strategy import synthetic
from tradelab.strategy.validate import validate_file
from tradelab.symbols import trading_day

from .test_evolver import FAM, ROOT

UTC = timezone.utc
DAYS = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]
START, END = datetime(2026, 2, 2, tzinfo=UTC), datetime(2026, 3, 14, tzinfo=UTC)


def breakout() -> dict:
    return {"tsf": "1.1", "meta": {"id": "brk", "version": 1}, "market": {"symbols": ["EURUSD"], "timeframes": ["M15"]},
            "session": {"timezone": "UTC", "days": DAYS[:5]},
            "indicators": {"atr": {"fn": "atr", "length": 5}},
            "open": {"long": {"trigger": "close > highest(high, 3)[1]"},
                     "short": {"trigger": "close < lowest(low, 3)[1]"}, "one_position": True},
            "close": {"stop_loss": {"atr": 1.0}, "take_profit": {"r": 1.5}, "time_exit": "4h"}}


@pytest.fixture(scope="module")
def m1():
    s = synthetic.m1("EURUSD", 70, 5, start=datetime(2026, 1, 5, tzinfo=UTC))
    return [Bar(datetime.fromtimestamp(t, UTC), o, h, lo, c, v)
            for t, o, h, lo, c, v in zip(s.time, s.open, s.high, s.low, s.close, s.volume)]


def run(tmp_path, doc, m1, context=False):
    p = tmp_path / f"d{abs(hash(json.dumps(doc, sort_keys=True)))}.tsf.yaml"
    p.write_text(yaml.safe_dump(doc), encoding="utf-8")
    day = trading_day("EURUSD")
    plan = warmup_plan(doc, "EURUSD", "M15")
    eng = BackfillEngine(costs={"EURUSD": Costs("EURUSD", 0.0, 0.0, 0.0)})
    warm = {x: [b for b in resample(m1, x, day=day) if b.time < START][-n:] for x, n in plan.items()}
    st = eng.start(p, "EURUSD", "M15", START, END, warm, context=context)
    st = eng.run_month(json.loads(json.dumps(st)), {**{x: resample(m1, x, START, END, day=day) for x in plan},
                                                    "M1": [b for b in m1 if START <= b.time < END]})
    return eng.finish(st)


def test_the_features_run_records_the_engines_numbers_at_each_signal(tmp_path, m1):
    plain = run(tmp_path, breakout(), m1)
    got = run(tmp_path, F.with_context(breakout()), m1, context=True)
    assert "trade_context" not in plain and plain["trades"] >= 30
    assert len(got["trade_context"]) == len(got["trade_log"])
    for row, ctx in zip(got["trade_log"], got["trade_context"]):
        assert set(ctx) == {F.key(f) for f in F.FEATURES}
        o = datetime.fromisoformat(row[0])                     # a market entry fills at the signal bar's close time
        if o.weekday() != 6:                                   # (a Friday signal fills at Sunday's reopen)
            assert ctx["inv_hour"] == pytest.approx(o.hour + o.minute / 60) and ctx["inv_weekday"] == o.weekday()
        assert 0.0 <= ctx["inv_range20"] <= 1.0 and ctx["inv_vol"] > 0
    assert all(isinstance(c["inv_trend_d1"], float) for c in got["trade_context"])   # D1, a context timeframe added
    assert sum(c["inv_trend_h4"] is not None for c in got["trade_context"]) > len(got["trade_context"]) // 2


def test_an_invented_filter_cuts_exactly_the_trades_the_proposer_removed(tmp_path, m1):
    got = run(tmp_path, F.with_context(breakout()), m1, context=True)
    inv = {"feature": "hour", "op": ">=", "cut": 12.0, "side": None}
    doc = V.apply(breakout(), [F.change(inv)])
    assert doc["filters"] == [{"name": "inv_hour_min", "when": "hour_of_day() >= 12"}]
    cut = run(tmp_path, doc, m1)
    assert cut["trades"] and all(datetime.fromisoformat(t[0]).hour >= 12 for t in cut["trade_log"])
    kept = [t[0] for t, c in zip(got["trade_log"], got["trade_context"]) if c["inv_hour"] >= 12]
    assert [t[0] for t in cut["trade_log"]][:5] == kept[:5]   # the same entries (later ones may differ: one position)
    side = V.apply(breakout(), [F.change({"feature": "vol", "op": "<=", "cut": 1.2, "side": "short"})])
    assert side["filters"] == {"short": [{"name": "inv_vol_short_max", "when": "(inv_atr14 / inv_atr100) <= 1.2"}]}
    assert side["indicators"]["inv_atr100"] == {"fn": "atr", "length": 100}


def test_a_version_with_an_invented_filter_is_valid_and_can_switch_it_off(tmp_path):
    doc = yaml.safe_load((ROOT / "strategies" / "archive" / FAM / "v1.tsf.yaml").read_text(encoding="utf-8"))
    inv = {"feature": "trend_d1", "op": ">=", "cut": -0.5, "side": "long"}
    ch = F.change(inv)
    new = V.apply(doc, [ch])
    assert "D1" in new["market"]["context_timeframes"] and new["indicators"]["inv_ema20_d1"]["tf"] == "D1"
    assert F.spec(inv) in new["evolution"]["optional_filters"] and F.taken(new) == {"trend_d1"}
    new["meta"]["version"] = 2
    p = tmp_path / "v2.tsf.yaml"
    p.write_text(yaml.safe_dump(new, sort_keys=False), encoding="utf-8")
    assert validate_file(p, root=ROOT).ok
    off = V.apply(new, [{"path": ch["path"], "from": "on", "to": "off"}])
    assert F.name_of(inv) not in V.filters_on(off) and F.name_of(inv) in V.filters_on(new)
    assert V.label([ch]) == "+inv_trend_d1_long_min [invented: trend_d1 >= -0.5 (long)]"
    with pytest.raises(ValueError):                             # a name that doesn't say what it cuts
        V.apply(doc, [{**ch, "path": V.FILTER + "inv_vol_min"}])


def test_names_say_the_feature():
    for f in F.FEATURES:
        for side in (None, "long", "short"):
            for op in (">=", "<="):
                assert F.feature_of(F.name_of({"feature": f, "op": op, "cut": 1.0, "side": side})) == f
    assert F.feature_of("trend_h1_l") is None and F.feature_of("inv_nothing_min") is None


def rows(n=600, bad=None, seed=1, sides=("long",)):
    """n trades over n/2 weekdays; feature `vol` uniform 0..2 (and `hour` 0..24); `bad(row)` -> it loses 1R more."""
    rng = random.Random(seed)
    out, day = [], datetime(2020, 1, 6, tzinfo=UTC)
    for i in range(n):
        if i % 2 == 0:
            day += timedelta(days=1 if day.weekday() < 4 else 3)
        t = {"exit": (day + timedelta(hours=10 + i % 2)).isoformat(), "r": rng.gauss(0.3, 1.0),
             "side": sides[i % len(sides)], "ctx": {"inv_vol": rng.uniform(0, 2), "inv_hour": rng.uniform(0, 24)}}
        if bad and bad(t):
            t["r"] -= 1.0
        out.append(t)
    return out


def days_of(rs):
    from tradelab.evolver.score import weekdays
    return weekdays(min(r["exit"] for r in rs)[:10], (datetime.fromisoformat(max(r["exit"] for r in rs)) + timedelta(days=1)).date())


def test_the_proposer_finds_a_planted_bad_corner():
    rs = rows(bad=lambda t: t["ctx"]["inv_vol"] < 0.4)
    pick, cuts = F.propose(rs, days_of(rs))
    assert pick[0]["feature"] == "vol" and pick[0]["op"] == ">=" and 0.3 <= pick[0]["cut"] <= 0.5
    assert len({p["feature"] for p in pick}) == len(pick) <= 3              # one cut a feature
    assert all(c["removed"] >= 0.15 * len(rs) and c["kept"] >= 100 for c in cuts)   # the floors
    assert len(cuts) > len(pick) and all("p" in c for c in cuts)            # every cut is returned (the ledger's)
    assert not [p for p in F.propose(rs, days_of(rs), skip={"vol"})[0] if p["feature"] == "vol"]


def test_unknown_values_are_cut_and_each_side_is_cut_apart():
    rs = rows(bad=lambda t: t["side"] == "short" and t["ctx"]["inv_vol"] > 1.5, sides=("long", "short"))
    for t in rs[::7]:
        t["ctx"]["inv_vol"] = None                             # unknown: any cut on it removes the trade
    pick, cuts = F.propose(rs, days_of(rs))
    assert pick[0] == {"feature": "vol", "op": "<=", "cut": pick[0]["cut"], "side": "short"}
    assert {c["side"] for c in cuts} == {None, "long", "short"}
    every = [c for c in cuts if c["side"] is None and c["feature"] == "vol"]
    assert all(c["removed"] >= len(rs[::7]) for c in every)


def test_too_few_trades_or_no_edge_proposes_nothing():
    assert F.propose(rows(n=120), days_of(rows(n=120))) == ([], [])       # each cut takes 20%+: < 100 left
    rs = rows(n=400, seed=9)
    pick, cuts = F.propose(rs, days_of(rs), best=50)
    assert cuts and len(pick) <= len(F.FEATURES)                            # noise: some cuts look good by luck,
    assert all(c["gain"] is not None for c in cuts)                         # which is why the climb judges them
