"""The backtester's costs beyond spread, commission and slippage (T-10, tools audit A-24): swaps per rollover
held, the spread by hour, and stop / limit entry orders, on hand-computed bar sequences (test_backtest.py's)."""
from datetime import datetime, timedelta, timezone

import pytest
import yaml

from tradelab.backtest.engine import COSTS_V, BackfillEngine
from tradelab.backtest.extra import Extra, extra_for, nights
from tradelab.execution.costs import Costs
from tradelab.market.bar_cache import resample
from tradelab.strategy.spec import SpecError

from .test_backtest import DAYS, FREE, ROOT, T0, flat, m15, run, strategy

UTC = timezone.utc
NY = (17 * 60, "America/New_York")


def ts(*a):
    return datetime(*a, tzinfo=UTC).timestamp()


# ---------------- rollovers ----------------
def test_nights_count_trading_day_closes_with_the_triple_one():
    # 2026-03-02 is a Monday; 17:00 New York = 22:00 UTC before the DST change on 03-08
    assert nights(ts(2026, 3, 2, 12), ts(2026, 3, 3, 12), NY, "wed") == 1
    assert nights(ts(2026, 3, 4, 12), ts(2026, 3, 5, 12), NY, "wed") == 3            # Wednesday: three nights
    assert nights(ts(2026, 3, 6, 12), ts(2026, 3, 9, 12), NY, "wed") == 1            # Friday's close only, no weekend ones
    assert nights(ts(2026, 3, 2, 12), ts(2026, 3, 9, 12), NY, "wed") == 7            # a week: 4 x 1 + 3
    assert nights(ts(2026, 3, 2, 12), ts(2026, 3, 9, 12), NY, "fri") == 7
    assert nights(ts(2026, 3, 2, 12), ts(2026, 3, 2, 21, 59), NY, "wed") == 0        # closed before the rollover
    assert nights(ts(2026, 3, 2, 12), ts(2026, 3, 9, 12), (0, "UTC"), "none") == 7   # crypto: every day


def test_the_costs_file_carries_swaps_and_the_rollover_spread():
    e = extra_for("EURUSD", ROOT)
    assert e.swap_long < 0 <= e.swap_short + 1e-12 and e.triple == "wed" and e.hour_factors.get(17, 1) > 1
    assert extra_for("BTCUSD", ROOT).hour_factors == {} and extra_for("BTCUSD", ROOT).triple == "none"
    assert all(v <= 0 for s in ("EURUSD", "XAUUSD", "USDJPY", "NAS100") for v in (extra_for(s, ROOT).swap_long,
                                                                                 extra_for(s, ROOT).swap_short))



def test_the_costs_file_widens_each_symbols_session_edges_and_slips_by_order_type():
    # T-75: the index spread outside the cash hours, GER40 on Berlin time, FX and gold at the rollover
    nas, ger, fx = extra_for("NAS100", ROOT), extra_for("GER40", ROOT), extra_for("EURUSD", ROOT)
    assert nas.hour_tz == "America/New_York" and nas.hour_factors.get(12, 1.0) == 1.0
    assert nas.hour_factors[17] > nas.hour_factors[20] > nas.hour_factors[5] > 1.0      # rollover > Asia > Europe
    assert ger.hour_tz == "Europe/Berlin" and ger.hour_factors.get(10, 1.0) == 1.0 and ger.hour_factors[23] >= 4
    assert fx.hour_factors[17] >= 7 and set(fx.hour_factors) == {17, 18}
    from tradelab.execution.costs import load_costs
    c = load_costs(ROOT)
    assert c["EURUSD"].market_slip == 0.5 and c["NAS100"].market_slip == c["GER40"].market_slip == 1.0
    assert c["EURUSD"].round_trip() == pytest.approx(c["EURUSD"].spread + c["EURUSD"].commission + 1.5 * c["EURUSD"].slippage)


def test_a_stop_pays_the_full_slippage_and_a_market_order_half():
    from tradelab.backtest.fills import entry_fill, first_exit, market_exit
    c = Costs("EURUSD", spread=0.0, commission=0.0, slippage=0.0002)
    assert entry_fill("long", 1.1, c) == pytest.approx(1.1001) and market_exit("long", 1.1, c) == pytest.approx(1.0999)
    assert entry_fill("long", 1.1, Costs("NAS100", 0.0, 0.0, 0.0002, 1.0)) == pytest.approx(1.1002)
    x = first_exit("long", 1.099, 1.102, (0.0, 1.1, 1.1, 1.0985), None, c)              # touched inside the bar
    assert x.kind == "sl" and x.price == pytest.approx(1.0988)
    x = first_exit("long", 1.099, 1.102, (0.0, 1.098, 1.098, 1.098), None, c)           # opened through it
    assert x.kind == "sl" and x.price == pytest.approx(1.0978)
    x = first_exit("long", 1.099, 1.102, (0.0, 1.1, 1.1025, 1.1), None, c)              # a take-profit: a limit
    assert x.kind == "tp" and x.price == pytest.approx(1.102)

# ---------------- swaps and the spread by hour in R ----------------
def run_x(path, bars15, extra, costs=FREE):
    m1 = []
    for k, (o, c, vol, pth) in enumerate(bars15):
        m1 += m15(T0 + timedelta(minutes=15 * k), o, c, vol, pth)
    eng = BackfillEngine(costs=costs, extra={"EURUSD": extra})
    st = eng.start(path, "EURUSD", "M15", T0, T0 + timedelta(minutes=15 * len(bars15)), {"M15": []})
    st = eng.run_month(st, {"M15": resample(m1, "M15"), "M1": m1})
    return eng.finish(st)


def test_a_position_held_over_the_rollover_pays_its_swap(tmp_path):
    # long at 1.1000, stop 0.0010 away, held from Monday 00:15 to the period's end on Tuesday (one rollover):
    # R = (0 - 0.0001) / 0.0010 = -0.1
    bars = [(1.1, 1.1, 7, ())] + flat(1.1, 100)
    s = run_x(strategy(tmp_path), bars, Extra(swap_long=-0.0001, triple="wed"))
    assert s["exits"] == {"END": 1} and s["r"] == pytest.approx(-0.1, abs=1e-6) and s["swap_r"] == pytest.approx(-0.1)
    assert s["costs_v"] == COSTS_V == 3
    assert run_x(strategy(tmp_path), [(1.1, 1.1, 7, ())] + flat(1.1, 40), Extra(swap_long=-0.0001))["r"] == 0.0


def test_the_spread_is_wider_in_the_listed_hours(tmp_path):
    c = {"EURUSD": Costs("EURUSD", spread=0.0002, commission=0.0, slippage=0.0)}
    bars = [(1.1, 1.1, 7, ())] + flat(1.1, 3)
    base = run_x(strategy(tmp_path), bars, Extra(), costs=c)
    wide = run_x(strategy(tmp_path), bars, Extra(hour_tz="UTC", hour_factors={0: 3.0}), costs=c)
    # a long buys at the ask: 1.1002 (x1) or 1.1006 (x3), and leaves at the bid 1.1000 at the end
    assert base["r"] == pytest.approx(-0.0002 / 0.0012, abs=1e-4)
    assert wide["r"] == pytest.approx(-0.0006 / 0.0016, abs=1e-4)


# ---------------- stop and limit entries ----------------
def ordered(tmp_path, order, mirror=False):
    doc = {"tsf": "1.1", "meta": {"id": "bt", "version": 1},
           "market": {"symbols": ["EURUSD"], "timeframes": ["M15"]},
           "session": {"timezone": "UTC", "days": DAYS},
           "open": {"long": {"trigger": "volume == 7", "order": order}, "one_position": True},
           "close": {"stop_loss": {"pips": 10}, "take_profit": {"r": 2}}}
    if mirror:
        doc["open"]["short"] = {"mirror_of": "long"}
    p = tmp_path / "bt.tsf.yaml"
    p.write_text(yaml.safe_dump(doc), encoding="utf-8")
    return p


def test_a_stop_entry_fills_at_its_price_inside_the_bar(tmp_path):
    # signal close 1.1000 (sl 1.0990, tp 1.1020); buy stop at 1.1005; the next bar climbs through it, then to the target
    p = ordered(tmp_path, {"type": "stop", "price": "close + 0.0005", "expire_bars": 2})
    s = run(p, [(1.1, 1.1, 7, ()), (1.1, 1.1003, 0, (1.1008,)), (1.1003, 1.1021, 0, (1.1021,))] + flat(1.1021, 2))
    assert s["trades"] == 1 and s["exits"] == {"TP": 1}
    assert s["r"] == pytest.approx((1.102 - 1.1005) / (1.1005 - 1.099), abs=1e-4)


def test_a_stop_entry_the_bar_opens_beyond_fills_at_the_open_with_slippage(tmp_path):
    c = {"EURUSD": Costs("EURUSD", spread=0.0, commission=0.0, slippage=0.0001)}
    p = ordered(tmp_path, {"type": "stop", "price": "close + 0.0005"})
    s = run(p, [(1.1, 1.1, 7, ()), (1.1009, 1.1009, 0, ())] + flat(1.1009, 2), costs=c)
    # a stop fill: 1.1009 + the full 0.0001; the period ends at market, 1.1009 - half of it: R = -0.00015 / 0.0020
    assert s["trades"] == 1 and s["r"] == pytest.approx(-0.00015 / 0.002, abs=1e-4)


def test_an_unreached_stop_entry_expires(tmp_path):
    p = ordered(tmp_path, {"type": "stop", "price": "close + 0.0005", "expire_bars": 2})
    s = run(p, [(1.1, 1.1, 7, ())] + flat(1.1, 4))
    assert s["trades"] == 0 and s["skipped_why"] == {"EXPIRED": 1} and s["pending_unfilled"] == 0


def test_a_limit_entry_fills_at_its_price_with_no_slippage(tmp_path):
    c = {"EURUSD": Costs("EURUSD", spread=0.0, commission=0.0, slippage=0.0001)}
    p = ordered(tmp_path, {"type": "limit", "price": "close - 0.0005", "expire_bars": 3})
    s = run(p, [(1.1, 1.1, 7, ()), (1.1, 1.0998, 0, (1.0994,)), (1.0998, 1.1021, 0, (1.1021,))] + flat(1.1021, 2), costs=c)
    assert s["exits"] == {"TP": 1} and s["r"] == pytest.approx((1.102 - 1.0995) / (1.0995 - 1.099), abs=1e-4)


def test_pending_entries_on_a_mirrored_side_or_without_a_price_are_refused(tmp_path):
    eng = BackfillEngine(costs=FREE)
    with pytest.raises(SpecError):
        eng.start(ordered(tmp_path, {"type": "stop"}), "EURUSD", "M15", T0, T0 + timedelta(days=1), {"M15": []})
    doc = yaml.safe_load(ordered(tmp_path, {"type": "stop", "price": "close"}).read_text(encoding="utf-8"))
    doc["open"]["long"]["order"] = {"type": "market"}
    doc["open"]["short"] = {"mirror_of": "long", "order": {"type": "stop", "price": "close"}}
    p = tmp_path / "m.tsf.yaml"
    p.write_text(yaml.safe_dump(doc), encoding="utf-8")
    with pytest.raises(SpecError):
        BackfillEngine(costs=FREE).start(p, "EURUSD", "M15", T0, T0 + timedelta(days=1), {"M15": []})
