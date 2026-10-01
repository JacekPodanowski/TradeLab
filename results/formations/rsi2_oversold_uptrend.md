# rsi2_oversold_uptrend · REJECTED

RSI(2) pullback in an established trend (Connors) (continuation). Claim: with the detected side, 0.5 ATR within 8h.
Tracks: EURUSD, GBPUSD, USDJPY, XAUUSD × H1. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.02 ATR, 90% CI top +0.06 < 0.1

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only). Day-clustered errors.

| group | events | days | excess ATR | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 9034 | 2547 | +0.019 | [-0.026, +0.064] | 0.4954 |
| high | 2915 | 1423 | +0.031 | [-0.036, +0.098] | 0.4440 |
| low | 3399 | 1564 | -0.018 | [-0.095, +0.059] | 0.7060 |
| mid | 2720 | 1591 | +0.051 | [-0.025, +0.126] | 0.2707 |
| long | 4734 | 2166 | +0.005 | [-0.055, +0.065] | 0.8838 |
| short | 4300 | 2056 | +0.033 | [-0.027, +0.094] | 0.3666 |
| 1st half | 4517 | 1286 | +0.009 | [-0.051, +0.069] | 0.8097 |
| 2nd half | 4517 | 1262 | +0.028 | [-0.039, +0.096] | 0.4849 |
| EURUSD@H1 | 2306 | 1883 | +0.044 | [-0.032, +0.120] | 0.3445 |
| GBPUSD@H1 | 2232 | 1835 | +0.018 | [-0.062, +0.099] | 0.7122 |
| USDJPY@H1 | 2268 | 1825 | -0.026 | [-0.106, +0.054] | 0.5924 |
| XAUUSD@H1 | 2228 | 1826 | +0.039 | [-0.036, +0.113] | 0.3952 |

Reached 0.5 ATR: 79% of events vs 76% baseline (excess +0.027, 90% CI [+0.019, +0.034]).
FDR: p 0.4954, BH q 0.8367 over 76 tests (every formation ever tested, the untested at p = 1).
Detected on 11719 bars of 253796; 9034 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 8 s._
