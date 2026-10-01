# nr7_breakout · REJECTED

NR7 narrow-range bar breakout (Crabel) (breakout). Claim: with the detected side, 1.0 ATR within 10 bars, in 50% of cases.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD × M15, H1. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: moves the other way: excess -0.02 ATR (q 0.001); the inverse nr7_breakout_inverse: rejected

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only). Day-clustered errors.

| group | events | days | excess ATR | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 138965 | 2607 | -0.023 | [-0.033, -0.013] | 0.0001 |
| high | 47407 | 2515 | -0.039 | [-0.053, -0.024] | 0.0000 |
| low | 50363 | 2476 | -0.008 | [-0.026, +0.010] | 0.4586 |
| mid | 41195 | 2566 | -0.024 | [-0.041, -0.006] | 0.0263 |
| long | 70132 | 2605 | -0.021 | [-0.039, -0.004] | 0.0429 |
| short | 68833 | 2605 | -0.025 | [-0.043, -0.007] | 0.0225 |
| 1st half | 69482 | 1350 | -0.033 | [-0.047, -0.019] | 0.0001 |
| 2nd half | 69483 | 1258 | -0.013 | [-0.026, +0.000] | 0.1106 |
| BTCUSD@H1 | 3740 | 2091 | -0.059 | [-0.121, +0.002] | 0.1135 |
| BTCUSD@M15 | 15324 | 2281 | +0.010 | [-0.021, +0.041] | 0.6007 |
| EURUSD@H1 | 3873 | 2310 | -0.058 | [-0.111, -0.006] | 0.0686 |
| EURUSD@M15 | 16937 | 2596 | -0.045 | [-0.070, -0.020] | 0.0028 |
| GBPUSD@H1 | 3938 | 2341 | +0.002 | [-0.049, +0.052] | 0.9587 |
| GBPUSD@M15 | 16944 | 2597 | -0.055 | [-0.081, -0.030] | 0.0003 |
| NAS100@H1 | 3763 | 2304 | +0.010 | [-0.045, +0.064] | 0.7722 |
| NAS100@M15 | 15877 | 2584 | -0.012 | [-0.042, +0.018] | 0.5047 |
| USDJPY@H1 | 4131 | 2403 | -0.021 | [-0.079, +0.036] | 0.5363 |
| USDJPY@M15 | 17332 | 2597 | -0.029 | [-0.055, -0.004] | 0.0584 |
| XAUUSD@H1 | 3678 | 2259 | +0.008 | [-0.047, +0.064] | 0.8043 |
| XAUUSD@M15 | 15974 | 2580 | -0.012 | [-0.038, +0.013] | 0.4265 |
| XTIUSD@H1 | 3133 | 1937 | -0.013 | [-0.072, +0.045] | 0.7113 |
| XTIUSD@M15 | 14321 | 2242 | -0.019 | [-0.046, +0.009] | 0.2651 |

Reached 1.0 ATR: 53% of events vs 55% baseline (excess -0.019, 90% CI [-0.021, -0.016]); claimed 50%.
FDR: p 0.0001, BH q 0.0010 over 70 tests (every formation ever tested, the untested at p = 1).
Detected on 203521 bars of 2133103; 138965 events after the no-overlap rule.

## Mini-backtest

Not run for this claim: the market moves the other way. The inverse was tested as a trade: [nr7_breakout_inverse](nr7_breakout_inverse.md) (rejected).

_Run time 1073 s._
