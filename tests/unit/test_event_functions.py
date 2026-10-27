"""The event calendar in the engine (the Event Lab part 2, docs/EVENTS.md): `event(K)`, `minutes_to(K)` and
`minutes_since(K)` in expressions, unknown wherever the calendar is silent, the same in the backtest and validate."""
import math
from datetime import date, datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

import numpy as np
import pytest
import yaml

from tradelab import events as ev
from tradelab.backtest.run import backtest
from tradelab.market.bar_cache import BarCache
from tradelab.paths import data_dir
from tradelab.strategy import synthetic
from tradelab.strategy.engine import Track
from tradelab.strategy.expr import Env, ExprError, Scope, compile_expr, evaluate
from tradelab.strategy.validate import validate_file

ROOT = Path(__file__).resolve().parents[2]
UTC = timezone.utc
NY = ZoneInfo("America/New_York")
DAYS = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]


def ny(s: str) -> float:
    return datetime.fromisoformat(s).replace(tzinfo=NY).timestamp()


def cal() -> ev.Calendar:
    """FOMC in 2024 and 2026 (2025 missing: a gap), a holiday in 2024."""
    return ev.Calendar([ev.make_event("FOMC", date(2024, 3, 20)), ev.make_event("FOMC", date(2024, 12, 18)),
                        ev.make_event("FOMC", date(2026, 1, 28)),
                        ev.make_event("US_HOLIDAY", date(2024, 7, 4), name="Independence Day")])


def run(text, times, calendar=None, params=None):
    t = np.asarray(times, dtype=np.float64)
    env = Env({"close": np.ones(len(t))}, len(t), ts=t, calendar=calendar if calendar is not None else cal())
    return evaluate(compile_expr(text, Scope(series={"close"}, params=params or {})), env).tolist()


def nan(x) -> bool:
    return isinstance(x, float) and math.isnan(x)


# ---------------- the calendar over a series ----------------
def test_minutes_to_and_since_count_to_the_event_and_are_zero_at_it():
    t = [ny("2024-03-20T12:00"), ny("2024-03-20T14:00"), ny("2024-03-20T15:30")]
    assert run("minutes_to(FOMC)", t) == [120.0, 0.0, (ny("2024-12-18T14:00") - t[2]) / 60]
    assert run("minutes_since(FOMC)", t)[1:] == [0.0, 90.0]


def test_the_answer_is_unknown_where_the_calendar_is_silent():
    t = [ny("2024-01-02T09:00"),        # before the first FOMC of a covered year: minutes_since unknown
         ny("2024-12-20T09:00"),        # after the last of 2024, and 2025 is not entered: minutes_to unknown
         ny("2025-06-01T09:00"),        # a year with no FOMC at all: both unknown, never "far away"
         ny("2026-02-01T09:00"),        # after the last event there is: minutes_to unknown
         ny("2019-05-01T09:00")]        # a year before everything
    to, since = run("minutes_to(FOMC)", t), run("minutes_since(FOMC)", t)
    assert not nan(to[0]) and nan(since[0])
    assert nan(to[1]) and since[1] == (t[1] - ny("2024-12-18T14:00")) / 60
    assert nan(to[2]) and nan(since[2])
    assert nan(to[3]) and since[3] == (t[3] - ny("2026-01-28T14:00")) / 60
    assert nan(to[4]) and nan(since[4])


def test_event_is_true_on_its_local_day_false_on_another_unknown_in_a_year_it_doesnt_cover():
    t = [ny("2024-07-04T00:30"), ny("2024-07-04T23:30"), ny("2024-07-05T00:30"), ny("2025-07-04T12:00"),
         datetime(2024, 7, 5, 2, 0, tzinfo=UTC).timestamp()]      # 22:00 on July 4 in New York, July 5 in UTC
    got = run("event(US_HOLIDAY)", t)
    assert got[:3] == [1.0, 1.0, 0.0] and nan(got[3]) and got[4] == 1.0
    fomc = run("event(FOMC)", [ny("2024-03-20T08:00"), ny("2024-03-21T08:00")])
    assert fomc == [1.0, 0.0]                                       # any kind: the event's own day


def test_an_unknown_event_stays_unknown_through_the_logic():
    t = [ny("2025-06-01T09:00"), ny("2024-03-20T12:00")]
    assert all(nan(x) for x in run("not event(FOMC)", t[:1]))
    got = run("minutes_to(FOMC) > 60 and close > 0", t)
    assert nan(got[0]) and got[1] == 1.0
    assert run("minutes_to(FOMC) > 60 or close > 0", t) == [1.0, 1.0]    # true or unknown is true


def test_the_kind_can_be_quoted_or_a_param_and_anything_else_is_refused():
    t = [ny("2024-03-20T12:00")]
    assert run('minutes_to("FOMC")', t) == run("minutes_to($k)", t, params={"k": "FOMC"}) == [120.0]
    for bad in ("minutes_to(FED)", "minutes_to(1)", "event()", "event(FOMC, CPI)", "minutes_since(close)",
                "minutes_to($n)"):
        with pytest.raises(ExprError):
            compile_expr(bad, Scope(series={"close"}, params={"n": 3}))


def test_no_bar_times_or_no_calendar_file_is_unknown(monkeypatch):
    env = Env({"close": np.ones(2)}, 2)                             # an env without bar times (an old example)
    assert all(nan(x) for x in evaluate(compile_expr("event(OPEX)", Scope(series={"close"})), env).tolist())

    def broken(*a, **k):
        raise ValueError("2026.yaml event 3: not a date")
    monkeypatch.setattr(ev, "load_calendar", broken)
    env = Env({"close": np.ones(1)}, 1, ts=np.array([ny("2026-03-20T12:00")]))
    assert nan(evaluate(compile_expr("event(OPEX)", Scope(series={"close"})), env).tolist()[0])


def test_the_repo_calendar_is_read_when_none_is_given():
    t = np.array([ny("2026-03-20T12:00"), ny("2026-03-19T12:00")])     # the March 2026 expiry (a Friday)
    env = Env({"close": np.ones(2)}, 2, ts=t)
    assert evaluate(compile_expr("event(OPEX)", Scope(series={"close"})), env).tolist() == [1.0, 0.0]
    assert isinstance(env.calendar, ev.Calendar) and len(env.calendar) > 100


# ---------------- the engine, validate and the backtest ----------------
def doc(trigger):
    return {"tsf": "1.1", "meta": {"id": "evt", "version": 1,
                                   "description": "Event test. Scope: XAUUSD H1."},
            "market": {"symbols": ["XAUUSD"], "timeframes": ["H1"]},
            "session": {"timezone": "UTC", "days": DAYS},
            "indicators": {"atr": {"fn": "atr", "length": 3}},
            "open": {"long": {"trigger": trigger}},
            "close": {"stop_loss": {"atr": 1.0}, "take_profit": {"r": 1.0}}}


def test_the_engine_gives_each_bar_its_close_time():
    data = synthetic.data_for("XAUUSD", ("H1",), days=30)
    tr = Track(doc("close > open and not event(OPEX)"), "XAUUSD", "H1")
    tr.prepare(data)
    assert np.array_equal(tr.env.ts, data["H1"].close_time)
    got = evaluate(compile_expr("event(OPEX)", tr.scope), tr.env)
    on = {datetime.fromtimestamp(t, NY).date() for t, x in zip(data["H1"].close_time, got) if x == 1.0}
    assert on == {date(2026, 3, 20)}                                # synthetic bars start 2026-03-02


def test_an_example_with_a_date_reads_the_calendar(tmp_path):
    d = doc("event(US_HOLIDAY) and close > open")
    d["examples"] = [{"name": "the observed Independence Day", "expect": {"long": "signal"},
                      "given": {"date": "2026-07-03", "time": "12:00", "close": 2, "open": 1, "atr": 1}},
                     {"name": "a working Thursday", "expect": {"long": {"rejected_at": "trigger"}},
                      "given": {"date": "2026-07-02", "time": "12:00", "close": 2, "open": 1, "atr": 1}},
                     {"name": "no date: unknown, never true", "expect": {"long": {"rejected_at": "trigger"}},
                      "given": {"close": 2, "open": 1, "atr": 1}}]
    p = tmp_path / "strategies" / "evt" / "v1.tsf.yaml"
    p.parent.mkdir(parents=True)
    p.write_text(yaml.safe_dump(d, sort_keys=False), encoding="utf-8")
    bad = [str(i) for i in validate_file(p, root=ROOT).issues if i.code == "E_EXAMPLE"]
    assert not bad, bad


class Source:
    name = "fake"

    def __init__(self, bars):
        self.bars = bars

    def fetch(self, symbol, tf, start, end):
        return [b for b in self.bars if start <= b.time < end]


def strategy(tmp_path, trigger, name):
    d = doc(trigger)
    d["meta"]["id"] = name
    p = tmp_path / "strategies" / name / "v1.tsf.yaml"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(yaml.safe_dump(d), encoding="utf-8")
    return p


def entry_days(summary) -> set:
    """The New York days the trades were filled on (a signal fills at its bar's close, on the same local day)."""
    return {datetime.fromisoformat(t[0]).astimezone(NY).date() for t in summary["trade_log"]}


def test_a_backtest_trades_only_on_the_event_day_or_never_on_it(tmp_path):
    from tradelab.broker.base import Bar
    s = synthetic.m1("XAUUSD", 30, 4, start=datetime(2026, 3, 2, tzinfo=UTC))
    bars = [Bar(datetime.fromtimestamp(t, UTC), o, h, lo, c, v)
            for t, o, h, lo, c, v in zip(s.time, s.open, s.high, s.low, s.close, s.volume)]
    a, b = datetime(2026, 3, 4, tzinfo=UTC), datetime(2026, 3, 31, tzinfo=UTC)
    run_ = lambda trig, name: backtest(strategy(tmp_path, trig, name), "XAUUSD", "H1", a, b,      # noqa: E731
                                       cache=BarCache(tmp_path / "bars", Source(bars)))
    only, never = run_("close > open and event(OPEX)", "on"), run_("close > open and not event(OPEX)", "off")
    assert only["trades"] > 0 and entry_days(only) == {date(2026, 3, 20)}
    assert never["trades"] > only["trades"] and date(2026, 3, 20) not in entry_days(never)


REAL = data_dir() / "bars" / "icmarkets" / "XAUUSD" / "M1"


@pytest.mark.skipif(not REAL.is_dir(), reason="real bars live on the Lab only (the Keeper runs this there)")
def test_on_real_bars_the_holiday_rule_enters_only_on_us_market_holidays(tmp_path):
    from tradelab.backtest.run import default_cache
    p = strategy(tmp_path, "event(US_HOLIDAY)", "real_evt")
    s = backtest(p, "XAUUSD", "H1", datetime(2023, 1, 1, tzinfo=UTC), datetime(2024, 1, 1, tzinfo=UTC),
                 cache=default_cache())
    assert s["trades"] > 0 and entry_days(s) <= set(ev.us_market_holidays(2023))
