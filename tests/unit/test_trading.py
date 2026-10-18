"""L3 execution: sizing, the safety limits, the live bar feed, and the Trader's trading loop end to end on an
in-memory broker (signal -> sized order with stops -> management -> close -> trade row in R)."""
import asyncio
import shutil
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest
import yaml

from tradelab.broker.base import SymbolInfo
from tradelab.execution import trading as T
from tradelab.execution.costs import NoCosts, costs_for
from tradelab.execution.risk import Book, Safety, Sizing, check, conversion_pair, quote_currency, size
from tradelab.market.feed import LiveBars
from tradelab.node.bundle import BundleStore, build
from tradelab.node.runtime import TraderRuntime
from tradelab.node.settings import TraderSettings
from tradelab.node.store import TraderStore

from .sim_broker import SimBroker

ROOT = Path(__file__).resolve().parents[2]
UTC = timezone.utc
FX = SymbolInfo("EURUSD", "EURUSD", "1", 5, 100_000, 0.01, 0.01, 100.0)
STRATEGY = {
    "tsf": "1.1",
    "meta": {"id": "test_always", "version": 1, "name": "t", "author": "test", "created": "2026-09-29",
             "scope": {"type": "general"}, "description": "[GENERAL] Works on: EURUSD.\ntest", "tags": [],
             "lineage": {"parent": None, "origin": "lab", "changes": []}},
    "market": {"symbols": ["EURUSD"], "timeframes": ["M1"]},
    "session": {"timezone": "UTC", "days": ["mon", "tue", "wed", "thu", "fri", "sat", "sun"],
                "entry_windows": [["00:00", "24:00"]]},
    "indicators": {"atr": {"fn": "atr", "length": 5}},
    "open": {"long": {"trigger": "close > 0", "order": {"type": "market"}}, "one_position": True},
    "close": {"stop_loss": {"atr": 2.0}, "take_profit": {"r": 2}, "time_exit_bars": 3},
}


# ---------------- sizing and safety ----------------
def test_size_rounds_down_and_measures_the_real_risk():
    s = size(100, 1.10000, 1.09950, FX)                  # 50 points: $50 per lot -> 2 lots
    assert s.lots == 2.0 and s.risk == pytest.approx(100)
    s = size(100, 1.10000, 1.09930, FX)                  # 70 points: 1.4286 -> 1.42 lots, $99.40 at risk
    assert s.lots == 1.42 and s.risk == pytest.approx(99.4) and s.risk <= 100


def test_a_stop_too_wide_for_the_minimum_lot_is_refused():
    s = size(100, 1.10000, 1.00000, FX)                  # 0.01 lot risks $100 ... fine
    assert s.lots == 0.01
    s = size(100, 1.10000, 0.80000, FX)                  # 0.01 lot would risk $300
    assert s.code == "MIN_LOT_TOO_RISKY" and s.lots == 0


def test_yen_quotes_are_converted_to_the_account_currency():
    assert quote_currency("USDJPY") == "JPY" and quote_currency("XAUUSD") == "USD" and quote_currency("NAS100") == "USD"
    assert conversion_pair("JPY") == ("USDJPY", True) and conversion_pair("GBP") == ("GBPUSD", False)
    jpy = SymbolInfo("USDJPY", "USDJPY", "4", 3, 100_000, 0.01, 0.01, 100.0)
    s = size(100, 150.000, 149.850, jpy, to_account=1 / 150)   # 15 pips on 1 lot = 15,000 JPY = $100
    assert s.lots == 1.0 and s.risk == pytest.approx(100)


def test_safety_limits_in_order():
    s = Safety()
    ok = Book(equity=1_000_000, peak_equity=1_000_000, day_start_equity=1_000_000, open_risk=0, positions=0)
    assert check(s, ok, 100, 1) is None
    assert check(s, Book(790_000, 1_000_000, 790_000, 0, 0), 100, 1) == "KILL_DRAWDOWN"
    assert check(s, Book(969_000, 1_000_000, 1_000_000, 0, 0), 100, 1) == "DAILY_LOSS_PAUSE"
    assert check(s, Book(1_000_000, 1_000_000, 1_000_000, 0, 400), 100, 1) == "MAX_POSITIONS"
    assert check(s, ok, 600, 1) == "MAX_RISK_PER_TRADE"
    assert check(s, ok, 100, 25) == "MAX_LOTS"
    assert check(s, Book(1_000_000, 1_000_000, 1_000_000, 99_950, 10), 100, 1) == "MAX_OPEN_RISK"


def test_safety_file_loads_and_costs_cover_every_active_symbol():
    s = Safety.load(ROOT / "control" / "safety.yaml")
    assert s.max_risk_per_trade_pct == 0.05 and s.max_positions_total == 400
    active = yaml.safe_load((ROOT / "control" / "symbols.yaml").read_text(encoding="utf-8"))["active"]
    for sym in active:
        c = costs_for(sym, ROOT)
        assert c.spread > 0 and c.round_trip() >= c.spread
    with pytest.raises(NoCosts):
        costs_for("NOPE", ROOT)


# ---------------- the live bar feed ----------------
def test_feed_builds_d1_from_h1_on_the_trading_day_and_only_closed_bars():
    sim = SimBroker()
    feed = LiveBars(sim)
    now = datetime(2026, 9, 29, 21, 30, tzinfo=UTC)          # 17:30 New York (EDT)
    d1 = asyncio.run(feed.get("EURUSD", "D1", 5, now))
    assert d1 and all(b.time.hour == 21 for b in d1)          # the day opens at 17:00 NY = 21:00 UTC in summer
    assert d1[-1].time + timedelta(days=1) <= now
    m5 = asyncio.run(feed.get("EURUSD", "M5", 20, now))
    assert m5[-1].time + timedelta(minutes=5) <= now and len(m5) >= 20
    asked = len(sim.placed)
    later = asyncio.run(feed.get("EURUSD", "M5", 20, now + timedelta(minutes=10)))
    assert later[-1].time == m5[-1].time + timedelta(minutes=10) and len(sim.placed) == asked


# ---------------- the trading loop ----------------
def make_trader(tmp_path, sim, bot=None, strategy=None, sizing=None, line="{enabled: true}"):
    root = tmp_path / "repo"
    for rel in ("control/safety.yaml", "control/symbols.yaml", "config/symbol_groups.yaml"):
        (root / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(ROOT / rel, root / rel)
    b = yaml.safe_load((ROOT / "control" / "bot.yaml").read_text(encoding="utf-8"))
    for k, v in (bot or {}).items():
        b[k] = {**b.get(k, {}), **v} if isinstance(v, dict) else v
    (root / "control" / "bot.yaml").write_text(yaml.safe_dump(b), encoding="utf-8")
    (root / "control" / "portfolio.yaml").write_text(f"families:\n  test_always: {line}\n", encoding="utf-8")
    if sizing is not None:
        (root / "control" / "sizing.yaml").write_text(yaml.safe_dump(sizing), encoding="utf-8")
    (root / "strategies" / "test_always").mkdir(parents=True)
    (root / "strategies" / "test_always" / "v1.tsf.yaml").write_text(yaml.safe_dump(strategy or STRATEGY), encoding="utf-8")
    (root / "config" / "brokers").mkdir(parents=True, exist_ok=True)
    data = tmp_path / "data"
    st = TraderSettings(token="t" * 20, node="t1", root=root, data=data, broker="sim")
    store = TraderStore(data / "trader.db")
    bundles = BundleStore(data)
    bundles.set_pending(build(root))
    bundles.apply_pending()
    rt = TraderRuntime(st, store, bundles, broker_factory=lambda: sim)
    rt.broker = sim
    rt.account = asyncio.run(sim.account())
    return rt


def tick(rt, sim, minute: int):
    """One bar close at `minute` (unix seconds, whole minute), then a poll that reconciles."""
    sim.clock = minute + 5
    rt.trading.last_minute = minute - 60
    asyncio.run(rt.trading.step(now=minute + 5))
    asyncio.run(rt.poll())


def rows(rt, kind):
    return [r["data"] for r in rt.store.rows(0, 10_000) if r["kind"] == kind]


@pytest.fixture(autouse=True)
def no_settle(monkeypatch):
    monkeypatch.setattr(T, "SETTLE_S", 0)


def next_minute(k=1):
    return (int(time.time()) // 60 + k) * 60


def test_signal_becomes_a_sized_order_with_stops(tmp_path):
    sim = SimBroker()
    rt = make_trader(tmp_path, sim)
    tick(rt, sim, next_minute())
    assert len(sim.placed) == 1
    req = sim.placed[0]
    assert req.side == "buy" and req.sl is not None and req.tp is not None and req.sl < req.tp
    assert req.label == "tl:t1:test_always@v1|EURUSD@M1" and req.client_id
    (op,) = rows(rt, "open")
    assert op["risk_money"] <= 100.0 + 1e-6 and op["risk_money"] > 50 and op["initial_sl"] == req.sl
    dec = rows(rt, "decision")
    assert dec[0]["outcome"] == "OPENED" and dec[0]["key"] == "test_always@v1|EURUSD@M1"
    ev = [r["code"] for r in rows(rt, "event")]
    assert "TRADING_LOADED" in ev
    loaded = next(r for r in rows(rt, "event") if r["code"] == "TRADING_LOADED")
    assert loaded["tracks"] == 1 and len(loaded["versions"]["test_always@v1"]) == 64


def test_one_position_then_time_exit_then_a_trade_row_in_r(tmp_path):
    sim = SimBroker()
    rt = make_trader(tmp_path, sim)
    m = next_minute()
    for k in range(5):
        tick(rt, sim, m + 60 * k)
    outcomes = [d["outcome"] for d in rows(rt, "decision")]
    assert outcomes[0] == "OPENED" and outcomes[1] == "ONE_POSITION"
    closes = [r for r in rows(rt, "manage") if r["action"] == "close"]
    assert closes and closes[0]["reason"] == "TIME"
    (tr,) = rows(rt, "trade")[:1]
    assert tr["exit_reason"] == "TIME" and tr["r"] == pytest.approx(tr["pnl"] / tr["risk_money"], abs=1e-3)
    assert not rt.store.tracked() or all(p in sim.pos for p in rt.store.tracked())


def test_a_stop_hit_at_the_broker_is_reconciled_as_sl(tmp_path):
    sim = SimBroker()
    rt = make_trader(tmp_path, sim)
    tick(rt, sim, next_minute())
    (pid,) = sim.pos
    sim.fill_close(pid, sim.pos[pid].sl)
    asyncio.run(rt.poll())
    (tr,) = rows(rt, "trade")
    assert tr["exit_reason"] == "SL" and tr["price_r"] == pytest.approx(-1, abs=0.02)
    assert tr["r"] == pytest.approx(tr["pnl"] / tr["risk_money"], abs=1e-3) and tr["r"] < tr["price_r"]    # commission counted
    assert not rt.store.tracked()


def test_stops_the_broker_did_not_attach_are_sent_again(tmp_path):
    sim = SimBroker(stops_late=True)
    rt = make_trader(tmp_path, sim)
    tick(rt, sim, next_minute())
    (pid,) = sim.pos
    assert sim.modified and sim.modified[0][0] == pid and sim.pos[pid].sl is not None
    assert "STOPS_RESENT" in [r["code"] for r in rows(rt, "event")]


def test_a_position_whose_stops_cannot_be_set_is_closed(tmp_path):
    sim = SimBroker(stops_late=True)
    sim.fail_modify = True
    rt = make_trader(tmp_path, sim)
    tick(rt, sim, next_minute())
    assert not sim.pos
    assert "STOPS_MISSING_CLOSED" in [r["code"] for r in rows(rt, "event")]
    assert rows(rt, "trade")[0]["exit_reason"] == "NO_STOPS"


def test_a_live_account_is_locked_without_the_owner_switches(tmp_path):
    sim = SimBroker(demo=False)
    rt = make_trader(tmp_path, sim)
    tick(rt, sim, next_minute())
    assert not sim.placed and rows(rt, "decision")[0]["outcome"] == "LIVE_LOCKED" and rt.mode == "standby"


def test_after_a_gap_entries_wait_for_the_reconciling_poll(tmp_path):
    sim = SimBroker()
    rt = make_trader(tmp_path, sim)
    m = next_minute()
    rt.trading.note_gap(time.time() - 3600, time.time())
    sim.clock = m + 5
    rt.trading.last_minute = m - 60
    asyncio.run(rt.trading.step(now=m + 5))
    assert rows(rt, "decision")[0]["outcome"] == "GAP_RECOVERY" and not sim.placed
    tick(rt, sim, m + 60)                                 # tick() polls after the step ...
    tick(rt, sim, m + 120)                                # ... so the next bar trades
    assert sim.placed


def test_a_stop_hit_while_asleep_is_offline_even_after_a_restart(tmp_path):
    sim = SimBroker()
    rt = make_trader(tmp_path, sim)
    tick(rt, sim, next_minute())
    (pid,) = sim.pos
    asleep = time.time()
    sim.clock = asleep
    sim.fill_close(pid, sim.pos[pid].sl)
    rt.trading.note_gap(asleep - 60, asleep + 60)
    again = TraderRuntime(rt.s, rt.store, rt.bundles, broker_factory=lambda: sim)     # the Trader restarts
    again.broker, again.account = sim, rt.account
    asyncio.run(again.poll())
    assert rows(again, "trade")[0]["exit_reason"] == "OFFLINE_SL"


def test_a_stale_signal_is_recorded_not_traded(tmp_path):
    sim = SimBroker()
    rt = make_trader(tmp_path, sim)
    tick(rt, sim, next_minute(-10))
    assert rows(rt, "decision")[0]["outcome"] == "STALE" and not sim.placed


def test_the_safety_file_refuses_an_oversized_risk(tmp_path):
    sim = SimBroker()
    rt = make_trader(tmp_path, sim, bot={"risk": {"per_trade": 1000}})     # 0.1% > 0.05% per trade
    tick(rt, sim, next_minute())
    assert rows(rt, "decision")[0]["outcome"] == "MAX_RISK_PER_TRADE" and not sim.placed


def _opened_risk(tmp_path, sizing, bot=None):
    sim = SimBroker()
    rt = make_trader(tmp_path, sim, bot=bot, sizing=sizing)
    tick(rt, sim, next_minute())
    return rows(rt, "decision")[0]["outcome"], rows(rt, "open")


def test_sizing_off_changes_nothing(tmp_path):
    _, base = _opened_risk(tmp_path / "a", None)
    _, off = _opened_risk(tmp_path / "b", {"enabled": False, "weights": {"test_always": 0.5}})
    assert base[0]["risk_money"] == off[0]["risk_money"]


def test_sizing_on_scales_the_family_risk_and_rounds_down(tmp_path):
    _, base = _opened_risk(tmp_path / "a", None)
    _, half = _opened_risk(tmp_path / "b", {"enabled": True, "weights": {"test_always": 0.5}})
    assert half[0]["risk_money"] <= 50 + 1e-6 and half[0]["risk_money"] == pytest.approx(base[0]["risk_money"] / 2, rel=0.1)


def test_sizing_never_passes_the_safety_cap(tmp_path):
    out, _ = _opened_risk(tmp_path, {"enabled": True, "weights": {"test_always": 3.0}}, bot={"risk": {"per_trade": 400}})
    assert out == "MAX_RISK_PER_TRADE"                  # 3 x 400 = 1200 > 0.05% of the account


def test_a_portfolio_size_trades_a_share_of_the_risk(tmp_path):
    sim = SimBroker()
    rt = make_trader(tmp_path / "a", sim, line="{enabled: true, size: 0.25}")
    tick(rt, sim, next_minute())
    _, base = _opened_risk(tmp_path / "b", None)
    assert rows(rt, "open")[0]["risk_money"] == pytest.approx(base[0]["risk_money"] / 4, rel=0.1)


def test_portfolio_sizes_take_only_a_share_up_to_1():
    port = {"families": {"a": {"size": 0.25}, "b": {"size": 2}, "c": {"size": True}, "d": {"size": -1}, "e": "x",
                         "f": {"enabled": True}}}
    assert T.portfolio_sizes(port) == {"a": 0.25}


def test_sizing_file_loads_defensively(tmp_path):
    assert Sizing.load(tmp_path / "none.yaml").weight("x") == 1.0
    p = tmp_path / "s.yaml"
    p.write_text("enabled: true\nweights: {a: 2, b: -1, c: x}\n", encoding="utf-8")
    s = Sizing.load(p)
    assert s.weight("a") == 2 and s.weight("b") == 1 and s.weight("zz") == 1


def test_paper_mode_records_without_orders(tmp_path):
    sim = SimBroker()
    rt = make_trader(tmp_path, sim, bot={"mode": "paper"})
    tick(rt, sim, next_minute())
    assert rows(rt, "decision")[0]["outcome"] == "PAPER" and not sim.placed


def test_a_failing_track_is_reported_once_and_the_others_still_run(tmp_path):
    sim = SimBroker()
    rt = make_trader(tmp_path, sim)
    rt.trading.load()
    good = rt.trading.live[0]
    bad = T.Live("bad@v1|GBPUSD@M1", "bad@v1", "NOPE", "M1", good.track, good.need)     # unknown symbol: the broker refuses
    rt.trading.live.insert(0, bad)
    m = next_minute()
    tick(rt, sim, m)
    tick(rt, sim, m + 60)
    errs = [r for r in rows(rt, "event") if r["code"] == "TRACK_ERROR"]
    assert len(errs) == 1 and errs[0]["key"] == "bad@v1|GBPUSD@M1"
    assert sim.placed and "LOOP_ERROR" not in [r["code"] for r in rows(rt, "event")]


def test_a_rate_limited_track_waits_and_tries_again(tmp_path, monkeypatch):
    from tradelab.broker.base import BrokerError
    sim = SimBroker()
    rt = make_trader(tmp_path, sim)
    monkeypatch.setattr(T, "RATE_PAUSE_S", 0)
    real, calls = sim.quote, []

    async def once_limited(logical):
        calls.append(logical)
        if len(calls) == 1:
            raise BrokerError("You are being rate limited", "BLOCKED_PAYLOAD_TYPE")
        return await real(logical)
    sim.quote = once_limited
    tick(rt, sim, next_minute())
    assert sim.placed and "TRACK_ERROR" not in [r["code"] for r in rows(rt, "event")]


def test_a_market_order_prices_from_a_fresh_quote_and_records_the_drift(tmp_path):
    from tradelab.broker.base import Quote
    sim = SimBroker()
    rt = make_trader(tmp_path, sim)
    real, calls = sim.quote, []

    async def stale_then_fresh(logical):              # the bar close's quote is 10 s old and 0.001 lower
        q = await real(logical)
        calls.append(logical)
        if len(calls) == 1:
            return Quote(logical, q.bid - 0.001, q.ask - 0.001, datetime.fromtimestamp(time.time() - 10, UTC))
        return q
    sim.quote = stale_then_fresh
    tick(rt, sim, next_minute())
    assert len(sim.placed) == 1 and len(calls) >= 2
    (order,) = rows(rt, "order")
    assert order["drift"] == pytest.approx(0.001) and order["quote_age_s"] < 1
    assert order["slippage"] == pytest.approx(order["price"] - order["ask"])


def test_standby_refuses_new_trades_but_keeps_managing(tmp_path):
    sim = SimBroker()
    rt = make_trader(tmp_path, sim)
    m = next_minute()
    tick(rt, sim, m)
    rt.set_mode("standby", "test")
    for k in range(1, 5):
        tick(rt, sim, m + 60 * k)
    assert len(sim.placed) == 1 and rows(rt, "trade")[0]["exit_reason"] == "TIME"
    assert "NOT_TRADING" in [d["outcome"] for d in rows(rt, "decision")]


def test_the_daily_loss_check_reads_the_equity_at_the_bar_close_not_the_last_poll(tmp_path):
    # the partner's TB-1 #3: a loss booked after the last poll must stop the next entry (their bot let one through)
    sim = SimBroker()
    rt = make_trader(tmp_path, sim)
    rt.trading._book(1_000_000)                               # the UTC day starts at 1,000,000
    sim.balance = 960_000                                      # 4% lost since the last poll (the limit is 3%)
    m = next_minute()
    sim.clock = m + 5
    rt.trading.last_minute = m - 60
    asyncio.run(rt.trading.step(now=m + 5))                    # no poll in between
    assert not sim.placed and rows(rt, "decision")[0]["outcome"] == "DAILY_LOSS_PAUSE"
    assert rt.account.balance == 960_000


# ---------------- stop and limit entries (I-010, T-34) ----------------
def pending_strategy(kind="stop", price="close + 0.0002", expire_bars=2):
    doc = yaml.safe_load(yaml.safe_dump(STRATEGY))
    doc["open"]["long"]["order"] = {"type": kind, "price": price, "expire_bars": expire_bars}
    doc["close"].pop("time_exit_bars")
    return doc


def outcomes(rt):
    return [d["outcome"] for d in rows(rt, "decision")]


def test_a_stop_entry_waits_at_its_price_and_its_fill_becomes_a_tracked_position(tmp_path):
    sim = SimBroker()
    rt = make_trader(tmp_path, sim, strategy=pending_strategy())
    m = next_minute()
    tick(rt, sim, m)
    (req,) = sim.placed
    q = asyncio.run(sim.quote("EURUSD"))
    assert req.kind == "stop" and req.price > q.ask and req.sl < req.price < req.tp and req.expires is not None
    assert outcomes(rt) == ["PENDING"] and not rt.store.tracked() and not rows(rt, "open")
    (oid,) = rt.trading.pending()
    assert rows(rt, "order")[0]["order_id"] == oid and rows(rt, "order")[0]["type"] == "stop"
    book = rt.trading._book(1_000_000)
    assert book.positions == 1 and book.open_risk == pytest.approx(rt.trading.pending()[oid]["planned_risk"])
    pid = sim.fill_pending(oid)
    asyncio.run(rt.poll())                                         # the poll sees the fill
    assert not rt.trading.pending() and pid in rt.store.tracked()
    (op,) = rows(rt, "open")
    assert op["entry"] == pytest.approx(req.price) and op["order_type"] == "stop" and op["slippage"] == pytest.approx(0)
    assert op["initial_sl"] == req.sl and op["risk_money"] <= 150 and op["open_bar"] < op["last_bar"] + 60
    tick(rt, sim, m + 60)
    assert outcomes(rt)[-1] == "ONE_POSITION"                       # a position now, like any other
    sim.fill_close(pid, sim.pos[pid].sl)
    asyncio.run(rt.poll())
    assert rows(rt, "trade")[0]["exit_reason"] == "SL"


@pytest.mark.parametrize("bars, first", [(1, "EXPIRED"), (3, "REPLACED")])
def test_an_entry_expires_after_its_bars_or_a_new_signal_replaces_it(tmp_path, bars, first):
    sim = SimBroker()
    rt = make_trader(tmp_path, sim, strategy=pending_strategy(expire_bars=bars))
    m = next_minute()
    tick(rt, sim, m)
    (old,) = rt.trading.pending()
    tick(rt, sim, m + 60)                                          # one bar later the trigger fires again
    assert old not in sim.waiting and old not in rt.trading.pending()
    assert outcomes(rt) == ["PENDING", first, "PENDING"]
    assert len(rt.trading.pending()) == 1 and len(sim.waiting) == 1


def test_an_entrys_expiry_can_be_a_param(tmp_path):
    """Found by the library test (2026-10-05): `expire_bars: $expire` failed to load; a $param is read like a number."""
    doc = pending_strategy(expire_bars="$expire")
    doc.setdefault("params", {})["expire"] = 1
    sim = SimBroker()
    rt = make_trader(tmp_path, sim, strategy=doc)
    m = next_minute()
    tick(rt, sim, m)
    tick(rt, sim, m + 60)
    assert outcomes(rt)[:2] == ["PENDING", "EXPIRED"]


def test_a_family_dropped_from_the_bundle_has_its_waiting_entry_cancelled(tmp_path):
    """Found on the demo (T-38): a removed family's stop entry stayed at the broker until its expiry, aged by nobody."""
    sim = SimBroker()
    rt = make_trader(tmp_path, sim, strategy=pending_strategy(expire_bars=5))
    m = next_minute()
    tick(rt, sim, m)
    (oid,) = rt.trading.pending()
    root = tmp_path / "repo"
    shutil.rmtree(root / "strategies" / "test_always")
    (root / "control" / "portfolio.yaml").write_text("families: {}\n", encoding="utf-8")
    rt.bundles.set_pending(build(root))
    rt.bundles.apply_pending()
    tick(rt, sim, m + 60)
    assert not rt.trading.pending() and oid not in sim.waiting and outcomes(rt)[-1] == "CANCELLED"


def test_an_archived_familys_open_position_is_closed(tmp_path):
    """The owner (2026-10-05): when a strategy is archived, its positions close; a family only dropped keeps them."""
    for archived, closed in ((["test_always"], True), ([], False)):
        sim = SimBroker()
        rt = make_trader(tmp_path / str(closed), sim, bot={"risk": {"max_positions": 1}})
        m = next_minute()
        tick(rt, sim, m)
        (pid,) = rt.store.tracked()
        root = tmp_path / str(closed) / "repo"
        shutil.rmtree(root / "strategies" / "test_always")
        (root / "control" / "portfolio.yaml").write_text(f"families: {{}}\narchived: {archived}\n", encoding="utf-8")
        rt.bundles.set_pending(build(root))
        rt.bundles.apply_pending()
        tick(rt, sim, m + 60)
        closes = [r for r in rows(rt, "manage") if r["action"] == "close"]
        assert (pid not in sim.pos) is closed and bool(closes) is closed
        if closed:
            assert closes[0]["reason"] == "ARCHIVED"


def test_a_price_already_reached_trades_at_market_and_a_vanished_order_is_recorded(tmp_path):
    sim = SimBroker()
    rt = make_trader(tmp_path, sim, strategy=pending_strategy(price="close - 0.0050"))   # a buy stop far below
    tick(rt, sim, next_minute())
    assert sim.placed[0].kind == "market" and outcomes(rt) == ["OPENED"]          # the backtester: the next open
    sim2 = SimBroker()
    rt2 = make_trader(tmp_path / "b", sim2, strategy=pending_strategy())
    tick(rt2, sim2, next_minute())
    (oid,) = rt2.trading.pending()
    sim2.waiting.pop(oid)                                          # cancelled at the broker (by hand, or its expiry)
    asyncio.run(rt2.poll())
    assert not rt2.trading.pending() and outcomes(rt2)[-1] == "ORDER_GONE" and not rt2.store.tracked()


def test_a_waiting_entry_survives_a_restart_and_fills_once(tmp_path):
    sim = SimBroker()
    rt = make_trader(tmp_path, sim, strategy=pending_strategy(expire_bars=5))
    tick(rt, sim, next_minute())
    (oid,) = rt.trading.pending()
    again = TraderRuntime(rt.s, rt.store, rt.bundles, broker_factory=lambda: sim)     # the Trader restarts
    again.broker, again.account = sim, rt.account
    asyncio.run(again.poll())
    assert oid in again.trading.pending()                          # still waiting at the broker: kept, not re-placed
    sim.fill_pending(oid)
    asyncio.run(again.poll())
    asyncio.run(again.poll())
    assert len(rows(again, "open")) == 1 and len(again.store.tracked()) == 1 and len(sim.placed) == 1


def test_the_backtester_and_the_trader_read_one_order_spec():
    from tradelab.strategy.engine import Track
    from tradelab.strategy.orders import entry_orders, reached
    doc = pending_strategy("limit", "low - 0.0001", 4)
    spec = entry_orders(doc, Track(doc, "EURUSD", "M1", point=0.00001, pip=0.0001, digits=5))
    assert set(spec) == {"long"} and spec["long"]["type"] == "limit" and spec["long"]["expire_bars"] == 4
    assert reached("long", "stop", 1.1, bid=1.09998, ask=1.1) and not reached("long", "stop", 1.1, 1.0999, 1.09995)
    assert reached("long", "limit", 1.1, 1.0999, 1.09995) and reached("short", "stop", 1.1, 1.1, 1.10002)
    assert not reached("short", "limit", 1.1, 1.0999, 1.09995)
    bad = pending_strategy()
    bad["open"]["long"]["order"]["type"] = "iceberg"
    with pytest.raises(Exception, match="unknown type"):
        entry_orders(bad, Track(bad, "EURUSD", "M1", point=0.00001, pip=0.0001, digits=5))


def test_a_dropped_socket_mid_step_is_a_reconnect_not_a_loop_error(tmp_path):
    from tradelab.analyzer.health import health
    from tradelab.broker.base import BrokerError
    sim = SimBroker()
    rt = make_trader(tmp_path, sim)
    real, calls = sim.positions, []

    async def drops_once():
        calls.append(1)
        if len(calls) == 1:
            raise BrokerError("connection lost (no close frame received or sent)", "DISCONNECTED")
        return await real()
    sim.positions = drops_once
    m = (int(time.time()) // 60) * 60
    sim.clock, rt.trading.last_minute, rt.last_poll = time.time(), m - 60, time.time()   # a bar close is due, no poll
    asyncio.run(rt._turn())
    codes = [r["code"] for r in rows(rt, "event")]
    assert "BROKER_DISCONNECTED" in codes and "LOOP_ERROR" not in codes and "TRACK_ERROR" not in codes
    assert rt.broker is None and rt._lost_at is not None
    rt._retry_at = 0
    asyncio.run(rt._turn())                                  # connects again (and polls, reconciling)
    assert rt.broker is sim and rt._lost_at is None and rows(rt, "event")[-1]["code"] != "LOOP_ERROR"
    evs = [{**r["data"], "time": r["time"]} for r in rt.store.rows(0, 10_000) if r["kind"] == "event"]
    h = health(evs, [], [], [], [], start=datetime.now(UTC) - timedelta(hours=1), end=datetime.now(UTC) + timedelta(minutes=1))
    assert h["reconnects"] == 1 and not h["errors"]          # the BRIEF: a reconnect, no error to wake the Executor for
