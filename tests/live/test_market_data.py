"""Live market data: every symbol and timeframe the strategy library needs is available and sane. Read-only."""
import warnings

import pytest
import yaml

from . import mt5const as K
from .conftest import ROOT, rates, skip_if_unavailable, strategy_usage

pytestmark = pytest.mark.live

SYMBOLS, TIMEFRAMES = strategy_usage()


@pytest.mark.parametrize("logical", SYMBOLS)
def test_symbol_exists_and_is_tradable(mt5, symbol_map, logical):
    skip_if_unavailable(logical)
    sym = symbol_map[logical]
    assert mt5.symbol_select(sym), f"{logical} -> {sym} not found; fix config/brokers/*.yaml"
    info = mt5.symbol_info(sym)
    assert info.visible and info.volume_min > 0 and info.trade_contract_size > 0
    assert info.trade_mode == K.SYMBOL_TRADE_MODE_FULL, f"{sym} trade_mode={info.trade_mode} (not fully tradable)"


@pytest.mark.parametrize("logical", SYMBOLS)
def test_live_tick(mt5, symbol_map, logical):
    skip_if_unavailable(logical)
    tick = mt5.symbol_info_tick(symbol_map[logical])
    assert tick is not None and tick.bid > 0 and tick.ask >= tick.bid, f"bad tick: {tick}"


@pytest.mark.parametrize("tf", TIMEFRAMES)
@pytest.mark.parametrize("logical", SYMBOLS)
def test_history_bars(mt5, symbol_map, logical, tf):
    skip_if_unavailable(logical)
    bars = rates(mt5, symbol_map[logical], tf, 300)
    assert len(bars) >= 300, f"only {len(bars)} {tf} bars for {logical}"
    times = [b["time"] for b in bars]
    assert times == sorted(times) and len(set(times)) == len(times), "bars not strictly increasing"
    assert all(b["low"] <= min(b["open"], b["close"]) and b["high"] >= max(b["open"], b["close"]) for b in bars)
    step = K.TF_SECONDS[tf]
    if tf != "D1":
        assert all((t % step) == 0 for t in times), f"{tf} bar times not aligned to {step}s"


@pytest.mark.parametrize("logical", SYMBOLS)
def test_min_lot_fits_risk_per_trade(mt5, symbol_map, logical):
    """Warns when even the minimum lot risks more than RISK per trade at a typical stop (R would be distorted)."""
    skip_if_unavailable(logical)
    per_trade = yaml.safe_load((ROOT / "control/bot.yaml").read_text(encoding="utf-8"))["risk"]["per_trade"]
    sym = symbol_map[logical]
    info = mt5.symbol_info(sym)
    bars = rates(mt5, sym, "M15", 20)
    stop = 1.5 * sum(b["high"] - b["low"] for b in bars) / len(bars)
    risk_min_lot = stop / info.trade_tick_size * info.trade_tick_value * info.volume_min
    print(f"{logical}: min lot {info.volume_min}, typical stop risk at min lot ${risk_min_lot:.2f}")
    if risk_min_lot > per_trade:
        warnings.warn(f"{logical}: min lot risks ${risk_min_lot:.0f} > ${per_trade} per trade at a typical stop")
