# bb_keltner_squeeze_release · REJECTED

Bollinger-inside-Keltner squeeze release (TTM Squeeze) (breakout). Claim: with the detected side, 2.0 ATR within 5 bars, in 50% of cases.
Tracks: XAUUSD, GBPUSD, NAS100, BTCUSD, XTIUSD × M15, M30, H1. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.00 ATR, 95% CI top +0.04 < 0.1

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour in the year). Day-clustered errors.

| group | events | days | excess ATR | 95% CI | p |
|---|---|---|---|---|---|
| **all** | 15384 | 2592 | +0.005 | [-0.032, +0.042] | 0.8068 |
| high | 4223 | 1677 | -0.049 | [-0.113, +0.015] | 0.1295 |
| low | 5863 | 1975 | +0.075 | [+0.012, +0.137] | 0.0191 |
| mid | 5298 | 2068 | -0.030 | [-0.090, +0.031] | 0.3356 |
| long | 7909 | 2405 | +0.054 | [+0.002, +0.107] | 0.0434 |
| short | 7475 | 2345 | -0.048 | [-0.101, +0.005] | 0.0744 |
| 1st half | 7692 | 1343 | -0.013 | [-0.065, +0.040] | 0.6370 |
| 2nd half | 7692 | 1249 | +0.022 | [-0.031, +0.074] | 0.4121 |
| BTCUSD@H1 | 456 | 453 | +0.145 | [-0.044, +0.334] | 0.1327 |
| BTCUSD@M15 | 1834 | 1422 | -0.007 | [-0.117, +0.103] | 0.9067 |
| BTCUSD@M30 | 998 | 942 | +0.136 | [+0.005, +0.267] | 0.0417 |
| GBPUSD@H1 | 412 | 408 | -0.105 | [-0.278, +0.069] | 0.2370 |
| GBPUSD@M15 | 1894 | 1598 | -0.041 | [-0.135, +0.052] | 0.3848 |
| GBPUSD@M30 | 1188 | 1145 | -0.060 | [-0.183, +0.062] | 0.3334 |
| NAS100@H1 | 273 | 273 | -0.076 | [-0.323, +0.170] | 0.5435 |
| NAS100@M15 | 1583 | 1390 | +0.006 | [-0.102, +0.114] | 0.9117 |
| NAS100@M30 | 982 | 952 | -0.001 | [-0.176, +0.174] | 0.9927 |
| XAUUSD@H1 | 386 | 381 | -0.117 | [-0.318, +0.085] | 0.2562 |
| XAUUSD@M15 | 1817 | 1470 | +0.028 | [-0.057, +0.113] | 0.5153 |
| XAUUSD@M30 | 970 | 930 | +0.060 | [-0.066, +0.186] | 0.3502 |
| XTIUSD@H1 | 262 | 260 | +0.197 | [-0.037, +0.431] | 0.0984 |
| XTIUSD@M15 | 1466 | 1275 | -0.017 | [-0.119, +0.085] | 0.7493 |
| XTIUSD@M30 | 863 | 843 | -0.006 | [-0.161, +0.150] | 0.9429 |

Reached 2.0 ATR: 27% of events vs 22% baseline (excess +0.043, 95% CI [+0.036, +0.050]); claimed 50%.
FDR: p 0.8068, BH q 1.0000 over 38 tests (every formation ever tested, the untested at p = 1).
Detected on 15384 bars of 2095490; 15384 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 228 s._
