# inside_bar_breakout · REJECTED

Inside-bar breakout (breakout). Claim: with the detected side, 1.0 ATR within 10 bars, in 40% of cases.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD × M15, H1. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.03 ATR, 95% CI top -0.02 < 0.1

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour in the year). Day-clustered errors.

| group | events | days | excess ATR | 95% CI | p |
|---|---|---|---|---|---|
| **all** | 103594 | 2607 | -0.030 | [-0.045, -0.016] | 0.0000 |
| high | 35764 | 2466 | -0.050 | [-0.071, -0.029] | 0.0000 |
| low | 33294 | 2415 | +0.006 | [-0.024, +0.035] | 0.7077 |
| mid | 34536 | 2569 | -0.044 | [-0.069, -0.019] | 0.0005 |
| long | 52910 | 2607 | -0.020 | [-0.046, +0.007] | 0.1433 |
| short | 50684 | 2604 | -0.041 | [-0.068, -0.014] | 0.0026 |
| 1st half | 51797 | 1309 | -0.040 | [-0.061, -0.019] | 0.0002 |
| 2nd half | 51797 | 1299 | -0.021 | [-0.041, -0.001] | 0.0440 |
| BTCUSD@H1 | 3605 | 2042 | -0.006 | [-0.087, +0.076] | 0.8941 |
| BTCUSD@M15 | 13812 | 2286 | -0.001 | [-0.042, +0.040] | 0.9622 |
| EURUSD@H1 | 3451 | 2171 | -0.125 | [-0.199, -0.052] | 0.0008 |
| EURUSD@M15 | 13354 | 2596 | -0.044 | [-0.080, -0.008] | 0.0165 |
| GBPUSD@H1 | 3558 | 2216 | -0.038 | [-0.106, +0.030] | 0.2770 |
| GBPUSD@M15 | 13709 | 2595 | -0.058 | [-0.095, -0.022] | 0.0017 |
| NAS100@H1 | 3494 | 2175 | +0.017 | [-0.063, +0.096] | 0.6808 |
| NAS100@M15 | 13353 | 2580 | -0.042 | [-0.083, +0.000] | 0.0507 |
| USDJPY@H1 | 3707 | 2225 | +0.003 | [-0.070, +0.075] | 0.9452 |
| USDJPY@M15 | 14132 | 2597 | -0.032 | [-0.066, +0.003] | 0.0736 |
| XAUUSD@H1 | 3601 | 2205 | +0.037 | [-0.035, +0.108] | 0.3113 |
| XAUUSD@M15 | 13818 | 2583 | -0.023 | [-0.058, +0.012] | 0.1905 |

Reached 1.0 ATR: 56% of events vs 58% baseline (excess -0.014, 95% CI [-0.017, -0.011]); claimed 40%.
FDR: p 0.0000, BH q 0.0017 over 47 tests (every formation ever tested, the untested at p = 1).
Detected on 140292 bars of 1877318; 103594 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 81 s._
