"""Broker connection: terminal, account and bridge are ready for TradeLab. Read-only."""
import time
from datetime import datetime, timezone

import pytest

from . import mt5const as K
from .conftest import bridge_address

pytestmark = pytest.mark.live


def test_bridge_reachable_and_terminal_connected(mt5):
    term = mt5.terminal_info()
    assert term is not None, f"no terminal info: {mt5.last_error()} (bridge {bridge_address()})"
    assert term.connected, "MT5 terminal is not connected to the broker server"


def test_account_is_demo(mt5, demo):
    assert demo.trade_mode == K.ACCOUNT_TRADE_MODE_DEMO


def test_account_is_hedging(demo):
    assert demo.margin_mode == K.ACCOUNT_MARGIN_MODE_RETAIL_HEDGING, \
        "account is NETTING - many strategy tracks on one symbol need a HEDGING account"


def test_account_can_trade(mt5, demo):
    assert demo.trade_allowed, "trading is not allowed for this account"
    assert demo.trade_expert, "expert/algo trading is not allowed for this account"
    assert mt5.terminal_info().trade_allowed, "Algo Trading is OFF in the terminal (toolbar button in the web view)"


def test_account_basics(demo):
    assert demo.balance > 0
    assert demo.currency == "USD", f"account currency is {demo.currency}; reports assume USD"


def test_bridge_latency(mt5, symbol_map):
    sym = next(iter(symbol_map.values()))
    mt5.symbol_select(sym)
    t0 = time.perf_counter()
    for _ in range(20):
        mt5.symbol_info_tick(sym)
    avg_ms = (time.perf_counter() - t0) / 20 * 1000
    print(f"bridge round-trip avg {avg_ms:.1f} ms")
    assert avg_ms < 500, f"bridge too slow: {avg_ms:.0f} ms per call"


def test_broker_clock_offset_is_whole_hours(mt5, tradable):
    """Broker server time = UTC + N hours. The bot derives its clock from this after sleep."""
    tick = mt5.symbol_info_tick(tradable)
    offset_s = tick.time - datetime.now(timezone.utc).timestamp()
    hours = round(offset_s / 3600)
    print(f"broker server time offset: UTC{hours:+d}h (residual {offset_s - hours * 3600:+.0f}s)")
    assert abs(offset_s - hours * 3600) < 120, "broker/local clock differ by a non-whole-hour amount (clock drift?)"
