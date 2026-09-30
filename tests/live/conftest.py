"""Live tests against a real broker DEMO account, through the Broker interface (any broker).

    pytest tests/live -m live                          # read-only
    pytest tests/live -m live_trading                  # places and closes minimum-size orders
    TRADELAB_LIVE_TESTS=1 pytest                       # everything, the live tests included (skipped by default)
    pytest tests/live -m live --broker pepperstone     # another broker (default: BROKER from .env)

Safety: every test refuses to run unless the account is a DEMO account. Test orders use the minimum
volume, the label "tl:test" (no Trader name, so the Trader never takes them for its own or another Trader's)
and the comment TEST_COMMENT, visible in cTrader, and a teardown closes them even when a test fails.
"""
import asyncio
from pathlib import Path

import pytest
import yaml

from tradelab.broker.base import NotConfigured
from tradelab.broker.registry import broker_name, open_broker

ROOT = Path(__file__).resolve().parents[2]
TEST_LABEL = "tl:test"
TEST_COMMENT = "TEST: TradeLab live test, not a strategy trade"


@pytest.fixture(scope="session")
def broker_choice(request):
    try:
        return request.config.getoption("--broker") or broker_name()
    except NotConfigured as e:
        pytest.skip(str(e))


@pytest.fixture
def live(broker_choice):
    """live(scenario) runs `async scenario(broker)` on a fresh demo connection and cleans up test orders."""
    def run(scenario):
        async def main():
            try:
                b = open_broker(broker_choice, root=ROOT)
            except NotConfigured as e:
                pytest.skip(f"{e}")
            async with b:
                acc = await b.account()
                if not acc.is_demo:
                    pytest.exit("REFUSING TO RUN: the connected account is not a DEMO account", returncode=3)
                try:
                    return await scenario(b)
                finally:
                    for p in await b.positions():
                        if p.label == TEST_LABEL:
                            await b.close_position(p.position_id)
                    for o in await b.orders():
                        if o.label == TEST_LABEL:
                            await b.cancel_order(o.order_id)
        return asyncio.run(main())
    return run


def strategy_usage():
    """(logical symbols, timeframes) used by the strategy library."""
    syms, tfs = set(), set()
    for p in (ROOT / "strategies").glob("*/v*.tsf.yaml"):
        m = yaml.safe_load(p.read_text(encoding="utf-8"))["market"]
        syms |= set(m["symbols"])
        tfs |= set(m.get("timeframes") or [m["timeframe"]]) | set(m.get("context_timeframes", []))
    return sorted(syms), sorted(tfs)


async def open_market(b, candidates=("BTCUSD", "ETHUSD", "EURUSD", "XAUUSD", "NAS100")):
    """A symbol whose market is open now (crypto first: it trades 24/7) and its quote."""
    for sym in candidates:
        if sym in b.profile.unavailable or sym not in b.profile.symbols:
            continue
        try:
            info = await b.symbol(sym)
            if info.tradable:
                return info, await b.quote(sym)
        except Exception:
            continue
    pytest.skip("no market open right now for the trading tests")
