"""Fixtures for tests against the real MT5 terminal (the `mt5` docker container).

Safety: every fixture that trades refuses to run unless the account is a DEMO account.
Test orders use magic TEST_MAGIC and minimum volume, and are always closed in teardown.
"""
import os
import socket
import time
from pathlib import Path

import pytest
import yaml

from . import mt5const as K

ROOT = Path(__file__).resolve().parents[2]
TEST_MAGIC = 990_001
TEST_COMMENT = "tl:test"


def bridge_address():
    host = os.getenv("TEST_MT5_HOST") or os.getenv("MT5_BRIDGE_HOST", "localhost")
    port = int(os.getenv("TEST_MT5_PORT") or os.getenv("MT5_BRIDGE_PORT", "8001"))
    try:
        socket.gethostbyname(host)          # "mt5" only resolves inside docker
    except OSError:
        host, port = "localhost", int(os.getenv("MT5_BRIDGE_HOST_PORT", "18001"))
    return host, port


@pytest.fixture(scope="session")
def mt5():
    mt5linux = pytest.importorskip("mt5linux", reason="pip install -r tests/requirements.txt")
    host, port = bridge_address()
    try:
        socket.create_connection((host, port), timeout=3).close()
    except OSError:
        pytest.skip(f"MT5 bridge not reachable at {host}:{port} - start it: docker compose up -d mt5")
    term = mt5linux.MetaTrader5(host=host, port=port)
    assert term.initialize(), f"initialize() failed: {term.last_error()}"
    login = os.getenv("MT5_LOGIN")
    if login and os.getenv("MT5_PASSWORD"):   # auto-created demo: no login in .env, use the terminal's account
        acc = term.account_info()
        if acc is None or acc.login != int(login):
            assert term.login(int(login), password=os.getenv("MT5_PASSWORD"), server=os.getenv("MT5_SERVER")), \
                f"login failed: {term.last_error()}"
    yield term
    # Only close our own connection. Never term.shutdown(): the MT5 session is shared by all clients.
    try:
        term.disconnect()
    except Exception:
        pass


@pytest.fixture(scope="session")
def demo(mt5):
    acc = mt5.account_info()
    if acc.trade_mode != K.ACCOUNT_TRADE_MODE_DEMO:
        pytest.exit("REFUSING TO RUN: the connected account is not a DEMO account", returncode=3)
    return acc


def broker_profile():
    profile = os.getenv("BROKER_PROFILE", "icmarkets")
    return yaml.safe_load((ROOT / f"config/brokers/{profile}.yaml").read_text(encoding="utf-8"))


def skip_if_unavailable(logical):
    """Symbols the broker profile marks as not tradable on this server are skipped, not failed."""
    reason = broker_profile().get("unavailable", {}).get(logical)
    if reason:
        pytest.skip(f"{logical}: {reason}")


@pytest.fixture(scope="session")
def symbol_map():
    return broker_profile()["symbols"]


def strategy_usage():
    """(logical symbols, timeframes) used by the strategy library."""
    syms, tfs = set(), set()
    for p in (ROOT / "strategies").glob("*/v*.tsf.yaml"):
        m = yaml.safe_load(p.read_text(encoding="utf-8"))["market"]
        syms |= set(m["symbols"])
        tfs |= set(m.get("timeframes") or [m["timeframe"]]) | set(m.get("context_timeframes", []))
    return sorted(syms), sorted(tfs, key=lambda t: K.TF_SECONDS[t])


def rates(mt5, symbol, tf, count):
    """Closed bars as a list of dicts (time, open, high, low, close)."""
    raw = mt5.copy_rates_from_pos(symbol, K.TIMEFRAME[tf], 1, count)
    if raw is None:
        return []
    try:
        import rpyc
        raw = rpyc.classic.obtain(raw)
    except Exception:
        pass
    return [{k: float(r[k]) for k in ("time", "open", "high", "low", "close")} for r in raw]


def filling_mode(mt5, symbol, price):
    """First filling mode the broker accepts for a market order on this symbol."""
    info = mt5.symbol_info(symbol)
    for mode in (K.ORDER_FILLING_FOK, K.ORDER_FILLING_IOC, K.ORDER_FILLING_RETURN):
        req = market_request(symbol, K.ORDER_TYPE_BUY, info.volume_min, price, fill=mode)
        chk = mt5.order_check(req)
        if chk is not None and chk.retcode == K.RETCODE_CHECK_OK:
            return mode
    pytest.fail(f"no filling mode accepted for {symbol}: {mt5.last_error()}")


def market_request(symbol, side, volume, price, sl=0.0, tp=0.0, fill=K.ORDER_FILLING_FOK, position=None, comment=TEST_COMMENT):
    req = {"action": K.TRADE_ACTION_DEAL, "symbol": symbol, "volume": float(volume), "type": side, "price": float(price),
           "sl": float(sl), "tp": float(tp), "deviation": 50, "magic": TEST_MAGIC, "comment": comment,
           "type_time": K.ORDER_TIME_GTC, "type_filling": fill}
    if position is not None:
        req["position"] = int(position)
    return req


def stop_distance(mt5, symbol):
    """A safe SL distance: ~2x the average M15 bar range, never inside the broker's stop level."""
    info = mt5.symbol_info(symbol)
    bars = rates(mt5, symbol, "M15", 20)
    avg_range = sum(b["high"] - b["low"] for b in bars) / max(1, len(bars))
    tick = mt5.symbol_info_tick(symbol)
    return max(2 * avg_range, 3 * info.trade_stops_level * info.point, 5 * (tick.ask - tick.bid))


def open_test_positions(mt5, symbol=None):
    found = mt5.positions_get(symbol=symbol) if symbol else mt5.positions_get()
    return [p for p in (found or []) if p.magic == TEST_MAGIC]


def send_order(mt5, request):
    """Send an order straight to the bridge and return MT5's raw result.

    The mt5linux client's order_send() wraps orders in a "safe send" layer (idempotency markers,
    retries, state verification) that raises instead of returning MT5's result and can hang on
    close requests. TradeLab's executor talks to the bridge directly, so the tests do too.
    """
    inner = getattr(mt5, "_async_client", None)
    if inner is not None and hasattr(inner, "_execute_order_grpc"):
        return mt5._run(inner._execute_order_grpc(dict(request), 0))
    return mt5.order_send(request)


def close_position(mt5, pos):
    tick = mt5.symbol_info_tick(pos.symbol)
    side, price = (K.ORDER_TYPE_SELL, tick.bid) if pos.type == K.POSITION_TYPE_BUY else (K.ORDER_TYPE_BUY, tick.ask)
    req = market_request(pos.symbol, side, pos.volume, price, fill=filling_mode(mt5, pos.symbol, price),
                         position=pos.ticket, comment=TEST_COMMENT + " close")
    return send_order(mt5, req)


def wait_for(fn, timeout=10.0, step=0.25):
    end = time.monotonic() + timeout
    while time.monotonic() < end:
        value = fn()
        if value:
            return value
        time.sleep(step)
    return fn()


@pytest.fixture(scope="session")
def tradable(mt5, demo, symbol_map):
    """A symbol whose market is open right now (crypto first, since it trades 24/7)."""
    term = mt5.terminal_info()
    assert term.trade_allowed, "Algo Trading is OFF in the MT5 terminal - enable it (web view: toolbar 'Algo Trading')"
    unavailable = broker_profile().get("unavailable", {})
    for logical in ("BTCUSD", "ETHUSD", "EURUSD", "XAUUSD", "NAS100"):
        if logical in unavailable:
            continue
        sym = symbol_map.get(logical)
        if not sym or not mt5.symbol_select(sym):
            continue
        info = mt5.symbol_info(sym)
        tick = mt5.symbol_info_tick(sym)
        if info is None or tick is None or info.trade_mode != K.SYMBOL_TRADE_MODE_FULL:
            continue
        chk = mt5.order_check(market_request(sym, K.ORDER_TYPE_BUY, info.volume_min, tick.ask))
        if chk is not None and chk.retcode == K.RETCODE_CHECK_OK:
            return sym
    pytest.skip("no market open right now for the trading tests")


@pytest.fixture
def cleanup(mt5):
    """Close every test position and cancel every test order, even when a test fails."""
    yield
    for pos in open_test_positions(mt5):
        close_position(mt5, pos)
    for order in mt5.orders_get() or []:
        if order.magic == TEST_MAGIC:
            send_order(mt5, {"action": K.TRADE_ACTION_REMOVE, "order": int(order.ticket)})


def same_price(a, b, digits):
    return round(a, digits) == round(b, digits)
