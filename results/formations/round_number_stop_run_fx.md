# round_number_stop_run_fx · REJECTED

Round-number (00/50) break acceleration in FX (continuation). Claim: with the detected side, 0.5 ATR within 1h.
Tracks: EURUSD, GBPUSD, USDJPY × M5, M15. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.00 ATR, 95% CI top +0.04 < 0.1

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour in the year). Day-clustered errors.

| group | events | days | excess ATR | 95% CI | p |
|---|---|---|---|---|---|
| **all** | 17886 | 2393 | +0.002 | [-0.034, +0.038] | 0.9041 |
| high | 13395 | 1912 | -0.014 | [-0.054, +0.026] | 0.4952 |
| low | 1027 | 662 | +0.042 | [-0.142, +0.226] | 0.6549 |
| mid | 3464 | 1539 | +0.053 | [-0.026, +0.133] | 0.1904 |
| long | 8811 | 2096 | -0.019 | [-0.072, +0.033] | 0.4681 |
| short | 9075 | 2133 | +0.023 | [-0.034, +0.080] | 0.4220 |
| 1st half | 8943 | 1406 | +0.002 | [-0.050, +0.054] | 0.9415 |
| 2nd half | 8943 | 988 | +0.003 | [-0.048, +0.053] | 0.9225 |
| EURUSD@M15 | 2158 | 1226 | -0.018 | [-0.089, +0.054] | 0.6268 |
| EURUSD@M5 | 1326 | 826 | +0.062 | [-0.077, +0.201] | 0.3781 |
| GBPUSD@M15 | 4398 | 1816 | +0.001 | [-0.044, +0.046] | 0.9686 |
| GBPUSD@M5 | 3087 | 1442 | -0.048 | [-0.135, +0.040] | 0.2850 |
| USDJPY@M15 | 4023 | 1505 | +0.009 | [-0.040, +0.057] | 0.7234 |
| USDJPY@M5 | 2894 | 1178 | +0.036 | [-0.054, +0.126] | 0.4367 |

Reached 0.5 ATR: 75% of events vs 73% baseline (excess +0.017, 95% CI [+0.010, +0.024]).
FDR: p 0.9041, BH q 1.0000 over 47 tests (every formation ever tested, the untested at p = 1).
Detected on 19712 bars of 3055521; 17886 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 23 s._
