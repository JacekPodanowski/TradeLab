# bb_keltner_squeeze_release · REJECTED

Bollinger-inside-Keltner squeeze release (TTM Squeeze) (breakout). Claim: with the detected side, 2.0 ATR within 5 bars, in 50% of cases.
Tracks: XAUUSD, GBPUSD, NAS100, BTCUSD, XTIUSD × M15, M30, H1. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 ATR, 90% CI top +0.04 < 0.1

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only). Day-clustered errors.

| group | events | days | excess ATR | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 15356 | 2592 | +0.006 | [-0.025, +0.038] | 0.7343 |
| high | 4328 | 1738 | -0.025 | [-0.078, +0.029] | 0.4470 |
| low | 6414 | 2036 | +0.034 | [-0.016, +0.083] | 0.2616 |
| mid | 4614 | 1976 | -0.002 | [-0.057, +0.053] | 0.9443 |
| long | 7889 | 2403 | +0.053 | [+0.009, +0.097] | 0.0495 |
| short | 7467 | 2345 | -0.043 | [-0.087, +0.002] | 0.1127 |
| 1st half | 7678 | 1345 | -0.010 | [-0.054, +0.034] | 0.7171 |
| 2nd half | 7678 | 1247 | +0.023 | [-0.022, +0.067] | 0.3999 |
| BTCUSD@H1 | 453 | 450 | +0.154 | [-0.005, +0.313] | 0.1113 |
| BTCUSD@M15 | 1830 | 1418 | -0.006 | [-0.098, +0.087] | 0.9211 |
| BTCUSD@M30 | 993 | 938 | +0.143 | [+0.033, +0.253] | 0.0324 |
| GBPUSD@H1 | 412 | 408 | -0.098 | [-0.244, +0.047] | 0.2638 |
| GBPUSD@M15 | 1894 | 1598 | -0.039 | [-0.117, +0.039] | 0.4152 |
| GBPUSD@M30 | 1188 | 1145 | -0.062 | [-0.165, +0.041] | 0.3247 |
| NAS100@H1 | 271 | 271 | -0.096 | [-0.300, +0.109] | 0.4409 |
| NAS100@M15 | 1583 | 1390 | +0.003 | [-0.088, +0.094] | 0.9552 |
| NAS100@M30 | 982 | 952 | +0.008 | [-0.138, +0.154] | 0.9257 |
| XAUUSD@H1 | 386 | 381 | -0.117 | [-0.285, +0.051] | 0.2527 |
| XAUUSD@M15 | 1817 | 1470 | +0.029 | [-0.043, +0.100] | 0.5118 |
| XAUUSD@M30 | 970 | 930 | +0.059 | [-0.046, +0.164] | 0.3551 |
| XTIUSD@H1 | 259 | 257 | +0.220 | [+0.024, +0.417] | 0.0648 |
| XTIUSD@M15 | 1462 | 1272 | -0.023 | [-0.109, +0.063] | 0.6655 |
| XTIUSD@M30 | 856 | 836 | +0.010 | [-0.121, +0.141] | 0.9012 |

Reached 2.0 ATR: 27% of events vs 22% baseline (excess +0.043, 90% CI [+0.037, +0.049]); claimed 50%.
FDR: p 0.7343, BH q 0.9031 over 51 tests (every formation ever tested, the untested at p = 1).
Detected on 15356 bars of 2095490; 15356 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 95 s._
