# rsi2_oversold_uptrend · REJECTED

RSI(2) pullback in an established trend (Connors) (continuation). Claim: with the detected side, 0.5 ATR within 8h.
Tracks: EURUSD, GBPUSD, USDJPY, XAUUSD × H1. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.02 ATR, 95% CI top +0.07 < 0.1

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour in the year). Day-clustered errors.

| group | events | days | excess ATR | 95% CI | p |
|---|---|---|---|---|---|
| **all** | 9034 | 2547 | +0.017 | [-0.037, +0.070] | 0.5374 |
| high | 3051 | 1475 | -0.011 | [-0.090, +0.067] | 0.7793 |
| low | 3055 | 1489 | +0.028 | [-0.070, +0.126] | 0.5723 |
| mid | 2928 | 1642 | +0.034 | [-0.051, +0.119] | 0.4298 |
| long | 4734 | 2166 | +0.002 | [-0.069, +0.074] | 0.9537 |
| short | 4300 | 2056 | +0.033 | [-0.039, +0.105] | 0.3707 |
| 1st half | 4517 | 1286 | +0.007 | [-0.064, +0.078] | 0.8510 |
| 2nd half | 4517 | 1262 | +0.027 | [-0.053, +0.107] | 0.5099 |
| EURUSD@H1 | 2306 | 1883 | +0.041 | [-0.050, +0.131] | 0.3775 |
| GBPUSD@H1 | 2232 | 1835 | +0.022 | [-0.074, +0.118] | 0.6567 |
| USDJPY@H1 | 2268 | 1825 | -0.028 | [-0.123, +0.067] | 0.5631 |
| XAUUSD@H1 | 2228 | 1825 | +0.033 | [-0.056, +0.122] | 0.4707 |

Reached 0.5 ATR: 79% of events vs 76% baseline (excess +0.026, 95% CI [+0.017, +0.035]).
FDR: p 0.5374, BH q 0.9539 over 47 tests (every formation ever tested, the untested at p = 1).
Detected on 11723 bars of 253796; 9034 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 20 s._
