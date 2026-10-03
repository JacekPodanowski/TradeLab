# inside_bar_breakout · REJECTED

Inside-bar breakout (breakout). Claim: with the detected side, 1.0 ATR within 10 bars, in 40% of cases.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD × M15, H1. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: moves the other way: excess -0.03 ATR (q 0.001); the inverse inside_bar_breakout_inverse: rejected

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only). Day-clustered errors.

| group | events | days | excess ATR | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 103477 | 2607 | -0.030 | [-0.042, -0.018] | 0.0001 |
| high | 36299 | 2495 | -0.051 | [-0.070, -0.033] | 0.0000 |
| low | 36320 | 2444 | -0.004 | [-0.027, +0.019] | 0.7684 |
| mid | 30858 | 2565 | -0.036 | [-0.057, -0.014] | 0.0069 |
| long | 52848 | 2607 | -0.017 | [-0.040, +0.005] | 0.1950 |
| short | 50629 | 2604 | -0.043 | [-0.066, -0.021] | 0.0015 |
| 1st half | 51737 | 1310 | -0.040 | [-0.057, -0.022] | 0.0002 |
| 2nd half | 51740 | 1298 | -0.020 | [-0.037, -0.004] | 0.0464 |
| BTCUSD@H1 | 3580 | 2026 | -0.009 | [-0.078, +0.060] | 0.8246 |
| BTCUSD@M15 | 13776 | 2281 | -0.003 | [-0.038, +0.031] | 0.8727 |
| EURUSD@H1 | 3451 | 2171 | -0.125 | [-0.186, -0.063] | 0.0008 |
| EURUSD@M15 | 13354 | 2596 | -0.045 | [-0.075, -0.014] | 0.0154 |
| GBPUSD@H1 | 3558 | 2216 | -0.039 | [-0.096, +0.019] | 0.2679 |
| GBPUSD@M15 | 13709 | 2595 | -0.058 | [-0.088, -0.027] | 0.0019 |
| NAS100@H1 | 3462 | 2170 | +0.026 | [-0.041, +0.094] | 0.5173 |
| NAS100@M15 | 13353 | 2580 | -0.040 | [-0.075, -0.005] | 0.0597 |
| USDJPY@H1 | 3707 | 2225 | +0.003 | [-0.058, +0.064] | 0.9367 |
| USDJPY@M15 | 14132 | 2597 | -0.031 | [-0.060, -0.002] | 0.0820 |
| XAUUSD@H1 | 3577 | 2199 | +0.040 | [-0.020, +0.101] | 0.2723 |
| XAUUSD@M15 | 13818 | 2583 | -0.026 | [-0.055, +0.004] | 0.1500 |

Reached 1.0 ATR: 56% of events vs 58% baseline (excess -0.014, 90% CI [-0.016, -0.011]); claimed 40%.
FDR: p 0.0001, BH q 0.0008 over 61 tests (every formation ever tested, the untested at p = 1).
Detected on 140111 bars of 1877318; 103477 events after the no-overlap rule.

## Mini-backtest

Not run for this claim: the market moves the other way. The inverse was tested as a trade: [inside_bar_breakout_inverse](inside_bar_breakout_inverse.md) (rejected).

_Run time 936 s._
