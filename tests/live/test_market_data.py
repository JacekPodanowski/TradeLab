"""Read-only: every symbol the strategies use exists at the broker and has enough clean history."""
import pytest

from tradelab.broker.base import SymbolUnavailable

from .conftest import strategy_usage

pytestmark = pytest.mark.live
SYMBOLS, TIMEFRAMES = strategy_usage()


@pytest.mark.parametrize("logical", SYMBOLS)
def test_symbol_exists_and_is_tradable(live, logical):
    async def s(b):
        if logical in b.profile.unavailable:
            pytest.skip(f"{logical}: {b.profile.unavailable[logical]}")
        try:
            info = await b.symbol(logical)
        except SymbolUnavailable as e:
            pytest.fail(f"{e} (run: tradelab broker symbols {b.name} --fix)")
        assert info.tradable and info.min_lots > 0 and info.digits >= 0
    live(s)


@pytest.mark.parametrize("tf", TIMEFRAMES)
def test_history_is_long_sorted_and_sane(live, tf):
    async def s(b):
        sym = "EURUSD" if "EURUSD" in b.profile.symbols else next(iter(b.profile.symbols))
        bars = await b.last_bars(sym, tf, 300)
        assert len(bars) == 300
        times = [x.time for x in bars]
        assert times == sorted(times) and len(set(times)) == 300
        assert all(x.low <= min(x.open, x.close) <= max(x.open, x.close) <= x.high for x in bars)
    live(s)
