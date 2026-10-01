# pdh_sweep_reversal · REJECTED

Previous-day high/low sweep and reversal (reversal). Claim: with the detected side, 1.0 ATR within 4h, in 55% of cases.
Tracks: EURUSD, GBPUSD, USDJPY, XAUUSD × M5, M15. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.03 ATR, 90% CI top +0.09 < 0.1

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only). Day-clustered errors.

| group | events | days | excess ATR | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 26831 | 2574 | +0.028 | [-0.037, +0.093] | 0.4730 |
| high | 11079 | 2145 | +0.014 | [-0.074, +0.101] | 0.7961 |
| low | 7707 | 1824 | +0.145 | [+0.019, +0.270] | 0.0579 |
| mid | 8045 | 2165 | -0.063 | [-0.162, +0.036] | 0.2937 |
| long | 12887 | 2222 | -0.016 | [-0.105, +0.073] | 0.7687 |
| short | 13944 | 2273 | +0.069 | [-0.019, +0.157] | 0.1947 |
| 1st half | 13415 | 1292 | +0.055 | [-0.034, +0.145] | 0.3098 |
| 2nd half | 13416 | 1283 | +0.001 | [-0.093, +0.095] | 0.9813 |
| EURUSD@M15 | 3329 | 1899 | +0.035 | [-0.058, +0.128] | 0.5371 |
| EURUSD@M5 | 3587 | 1985 | +0.161 | [+0.008, +0.315] | 0.0841 |
| GBPUSD@M15 | 3283 | 1847 | -0.068 | [-0.160, +0.024] | 0.2249 |
| GBPUSD@M5 | 3611 | 1964 | -0.028 | [-0.179, +0.124] | 0.7632 |
| USDJPY@M15 | 3143 | 1766 | +0.008 | [-0.082, +0.098] | 0.8807 |
| USDJPY@M5 | 3457 | 1862 | +0.058 | [-0.092, +0.207] | 0.5249 |
| XAUUSD@M15 | 3077 | 1762 | +0.018 | [-0.075, +0.112] | 0.7475 |
| XAUUSD@M5 | 3344 | 1865 | +0.032 | [-0.118, +0.183] | 0.7247 |

Reached 1.0 ATR: 74% of events vs 74% baseline (excess +0.001, 90% CI [-0.005, +0.006]); claimed 55%.
FDR: p 0.4730, BH q 0.7996 over 71 tests (every formation ever tested, the untested at p = 1).
Detected on 136405 bars of 4058423; 26831 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 48 s._
