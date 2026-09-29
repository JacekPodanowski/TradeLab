"""Our indicators against TA-Lib on fixed synthetic bars (tools audit A-05).

After the warm-up they must agree to 1e-8 of the price scale. Inside the warm-up (~10 x length bars) they
may differ: our ATR/ADX start one bar earlier (bar 0's true range is high - low) and our MACD line starts
at bar slow - 1, so the first values are seeded differently (docs/STRATEGY_FORMAT.md §3.5).
"""
import numpy as np
import pytest

from tradelab.strategy import indicators as I
from tradelab.strategy import synthetic

talib = pytest.importorskip("talib")

S = synthetic.resample(synthetic.m1("EURUSD", days=60, seed=11), "M15")
H, L, C = S.high, S.low, S.close
WARM = 400


def _stoch():
    return talib.STOCH(H, L, C, fastk_period=14, slowk_period=3, slowk_matype=0, slowd_period=3, slowd_matype=0)


CASES = {
    "sma": (lambda: I.sma(S, length=20)["value"], lambda: talib.SMA(C, 20)),
    "ema": (lambda: I.ema(S, length=20)["value"], lambda: talib.EMA(C, 20)),
    "wma": (lambda: I.wma(S, length=20)["value"], lambda: talib.WMA(C, 20)),
    "rsi": (lambda: I.rsi(S, length=14)["value"], lambda: talib.RSI(C, 14)),
    "atr": (lambda: I.atr(S, length=14)["value"], lambda: talib.ATR(H, L, C, 14)),
    "adx": (lambda: I.adx(S, length=14)["adx"], lambda: talib.ADX(H, L, C, 14)),
    "plus_di": (lambda: I.adx(S, length=14)["plus_di"], lambda: talib.PLUS_DI(H, L, C, 14)),
    "minus_di": (lambda: I.adx(S, length=14)["minus_di"], lambda: talib.MINUS_DI(H, L, C, 14)),
    "macd.line": (lambda: I.macd(S)["line"], lambda: talib.MACD(C, 12, 26, 9)[0]),
    "macd.signal": (lambda: I.macd(S)["signal"], lambda: talib.MACD(C, 12, 26, 9)[1]),
    "stoch.k": (lambda: I.stoch(S)["k"], lambda: _stoch()[0]),
    "stoch.d": (lambda: I.stoch(S)["d"], lambda: _stoch()[1]),
    "bbands.upper": (lambda: I.bbands(S)["upper"], lambda: talib.BBANDS(C, 20, 2.0, 2.0, 0)[0]),
    "stdev": (lambda: I.stdev(S, length=20)["value"], lambda: talib.STDDEV(C, 20, 1.0)),
    "roc": (lambda: I.roc(S, length=12)["value"], lambda: talib.ROC(C, 12)),
    "highest": (lambda: I.highest(S, length=20)["value"], lambda: talib.MAX(H, 20)),
    "lowest": (lambda: I.lowest(S, length=20)["value"], lambda: talib.MIN(L, 20)),
    "keltner.upper": (lambda: I.keltner(S, length=20, mult=1.5)["upper"],
                      lambda: talib.EMA(C, 20) + 1.5 * talib.ATR(H, L, C, 20)),
}


@pytest.mark.parametrize("name", sorted(CASES))
def test_indicator_matches_talib_after_warmup(name):
    ours, ref = (np.asarray(f(), dtype=np.float64) for f in CASES[name])
    assert not np.isnan(ours[WARM:]).any() and not np.isnan(ref[WARM:]).any()
    scale = np.nanmax(np.abs(ref))
    assert np.max(np.abs(ours[WARM:] - ref[WARM:])) <= 1e-8 * scale, name
