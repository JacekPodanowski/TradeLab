# four_bar_run_breakout · REJECTED

Four-bar run continuation (continuation). Claim: with the detected side, 1.0 ATR within 20 bars.
Tracks: XAUUSD, NAS100, US500 × M5, M15. Tested 2026-10-15, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: moves the other way: excess -0.04 R (q 0.000); the inverse four_bar_run_breakout_inverse: rejected

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 22988 | 2585 | -0.039 | [-0.051, -0.027] | 0.0000 |
| high | 8186 | 1908 | -0.040 | [-0.060, -0.021] | 0.0007 |
| low | 8001 | 1994 | -0.033 | [-0.053, -0.013] | 0.0076 |
| mid | 6801 | 2174 | -0.045 | [-0.066, -0.024] | 0.0005 |
| long | 12703 | 2556 | -0.039 | [-0.055, -0.022] | 0.0001 |
| short | 10285 | 2524 | -0.040 | [-0.057, -0.023] | 0.0001 |
| 1st half | 11494 | 1372 | -0.056 | [-0.073, -0.039] | 0.0000 |
| 2nd half | 11494 | 1213 | -0.022 | [-0.039, -0.005] | 0.0316 |
| NAS100@M15 | 2133 | 1547 | -0.024 | [-0.060, +0.011] | 0.2596 |
| NAS100@M5 | 5925 | 2373 | -0.039 | [-0.061, -0.016] | 0.0043 |
| US500@M15 | 1823 | 1400 | -0.036 | [-0.078, +0.007] | 0.1654 |
| US500@M5 | 4803 | 2205 | -0.020 | [-0.044, +0.005] | 0.1822 |
| XAUUSD@M15 | 2168 | 1569 | -0.034 | [-0.070, +0.001] | 0.1112 |
| XAUUSD@M5 | 6136 | 2396 | -0.063 | [-0.084, -0.041] | 0.0000 |

Target before stop: 48% of events vs 49% baseline (excess -0.018, 90% CI [-0.024, -0.013]).
FDR: p 0.0000, BH q 0.0000 over 552 tests (every formation ever tested, the untested at p = 1).
Detected on 26185 bars of 3109678; 22988 events after the no-overlap rule.

## Mini-backtest

Not run for this claim: the market moves the other way. The inverse was tested as a trade: [four_bar_run_breakout_inverse](four_bar_run_breakout_inverse.md) (rejected).

_Run time 122 s._
