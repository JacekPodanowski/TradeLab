# engulfing_at_extreme · REJECTED

Engulfing bar at a 20-bar extreme (reversal). Claim: with the detected side, 1.0 ATR within 10 bars, in 50% of cases.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD × M15, H1. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.04 ATR, 95% CI top -0.01 < 0.1

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour in the year). Day-clustered errors.

| group | events | days | excess ATR | 95% CI | p |
|---|---|---|---|---|---|
| **all** | 32035 | 2603 | -0.040 | [-0.072, -0.008] | 0.0132 |
| high | 10581 | 2223 | +0.002 | [-0.044, +0.049] | 0.9205 |
| low | 10591 | 2204 | -0.092 | [-0.156, -0.029] | 0.0044 |
| mid | 10863 | 2444 | -0.031 | [-0.082, +0.019] | 0.2197 |
| long | 15238 | 2588 | -0.013 | [-0.060, +0.033] | 0.5730 |
| short | 16797 | 2591 | -0.065 | [-0.113, -0.017] | 0.0086 |
| 1st half | 16017 | 1401 | -0.035 | [-0.080, +0.011] | 0.1331 |
| 2nd half | 16018 | 1203 | -0.046 | [-0.092, -0.001] | 0.0455 |
| BTCUSD@H1 | 822 | 748 | -0.183 | [-0.365, -0.001] | 0.0482 |
| BTCUSD@M15 | 3540 | 1885 | -0.101 | [-0.207, +0.005] | 0.0625 |
| EURUSD@H1 | 1091 | 994 | -0.029 | [-0.183, +0.126] | 0.7171 |
| EURUSD@M15 | 4545 | 2258 | +0.028 | [-0.049, +0.104] | 0.4774 |
| GBPUSD@H1 | 1173 | 1060 | -0.073 | [-0.210, +0.064] | 0.2969 |
| GBPUSD@M15 | 4698 | 2271 | -0.004 | [-0.079, +0.070] | 0.9079 |
| NAS100@H1 | 1018 | 943 | +0.026 | [-0.132, +0.183] | 0.7512 |
| NAS100@M15 | 4294 | 2235 | -0.035 | [-0.125, +0.055] | 0.4439 |
| USDJPY@H1 | 1078 | 973 | -0.037 | [-0.179, +0.106] | 0.6127 |
| USDJPY@M15 | 4373 | 2237 | -0.061 | [-0.136, +0.013] | 0.1066 |
| XAUUSD@H1 | 1068 | 974 | -0.114 | [-0.261, +0.033] | 0.1298 |
| XAUUSD@M15 | 4335 | 2233 | -0.051 | [-0.129, +0.028] | 0.2056 |

Reached 1.0 ATR: 61% of events vs 60% baseline (excess +0.003, 95% CI [-0.002, +0.009]); claimed 50%.
FDR: p 0.0132, BH q 0.1891 over 44 tests (every formation ever tested, the untested at p = 1).
Detected on 35714 bars of 1877318; 32035 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 92 s._
