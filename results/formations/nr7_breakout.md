# nr7_breakout · REJECTED

NR7 narrow-range bar breakout (Crabel) (breakout). Claim: with the detected side, 1.0 ATR within 10 bars, in 50% of cases.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD × M15, H1. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.02 ATR, 95% CI top -0.01 < 0.1

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour in the year). Day-clustered errors.

| group | events | days | excess ATR | 95% CI | p |
|---|---|---|---|---|---|
| **all** | 139211 | 2607 | -0.024 | [-0.036, -0.013] | 0.0000 |
| high | 46600 | 2508 | -0.035 | [-0.052, -0.018] | 0.0001 |
| low | 46081 | 2468 | -0.003 | [-0.025, +0.020] | 0.8015 |
| mid | 46530 | 2578 | -0.034 | [-0.054, -0.015] | 0.0006 |
| long | 70269 | 2605 | -0.026 | [-0.047, -0.005] | 0.0135 |
| short | 68942 | 2605 | -0.022 | [-0.043, -0.001] | 0.0433 |
| 1st half | 69605 | 1349 | -0.034 | [-0.051, -0.017] | 0.0001 |
| 2nd half | 69606 | 1259 | -0.014 | [-0.030, +0.001] | 0.0752 |
| BTCUSD@H1 | 3772 | 2113 | -0.061 | [-0.134, +0.012] | 0.1019 |
| BTCUSD@M15 | 15361 | 2286 | +0.012 | [-0.025, +0.050] | 0.5141 |
| EURUSD@H1 | 3873 | 2310 | -0.060 | [-0.123, +0.002] | 0.0588 |
| EURUSD@M15 | 16937 | 2596 | -0.046 | [-0.075, -0.016] | 0.0024 |
| GBPUSD@H1 | 3938 | 2341 | +0.004 | [-0.056, +0.065] | 0.8867 |
| GBPUSD@M15 | 16944 | 2597 | -0.057 | [-0.087, -0.027] | 0.0002 |
| NAS100@H1 | 3800 | 2307 | +0.004 | [-0.059, +0.068] | 0.8902 |
| NAS100@M15 | 15877 | 2584 | -0.012 | [-0.048, +0.023] | 0.4944 |
| USDJPY@H1 | 4131 | 2403 | -0.031 | [-0.099, +0.037] | 0.3700 |
| USDJPY@M15 | 17332 | 2597 | -0.030 | [-0.060, +0.001] | 0.0547 |
| XAUUSD@H1 | 3716 | 2272 | +0.002 | [-0.064, +0.069] | 0.9466 |
| XAUUSD@M15 | 15974 | 2580 | -0.012 | [-0.042, +0.018] | 0.4352 |
| XTIUSD@H1 | 3204 | 1960 | -0.025 | [-0.094, +0.043] | 0.4688 |
| XTIUSD@M15 | 14352 | 2247 | -0.019 | [-0.052, +0.014] | 0.2636 |

Reached 1.0 ATR: 53% of events vs 55% baseline (excess -0.019, 95% CI [-0.022, -0.017]); claimed 50%.
FDR: p 0.0000, BH q 0.0011 over 47 tests (every formation ever tested, the untested at p = 1).
Detected on 203969 bars of 2133103; 139211 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 77 s._
