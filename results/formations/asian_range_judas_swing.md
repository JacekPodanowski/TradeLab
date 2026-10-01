# asian_range_judas_swing · NEEDS_MORE_DATA

Asian-range false break at the London open ("Judas swing") (reversal). Claim: with the detected side, 1.0 ATR within 3h.
Tracks: EURUSD, GBPUSD, XAUUSD × M5, M15. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.10 ATR, q 0.367

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only). Day-clustered errors.

| group | events | days | excess ATR | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 9447 | 2426 | +0.102 | [-0.013, +0.217] | 0.1454 |
| high | 3043 | 1290 | +0.113 | [-0.060, +0.286] | 0.2832 |
| low | 3392 | 1389 | +0.106 | [-0.089, +0.301] | 0.3720 |
| mid | 3012 | 1536 | +0.086 | [-0.088, +0.261] | 0.4162 |
| long | 4746 | 1648 | +0.099 | [-0.076, +0.275] | 0.3504 |
| short | 4701 | 1652 | +0.104 | [-0.068, +0.277] | 0.3194 |
| 1st half | 4719 | 1211 | +0.044 | [-0.123, +0.212] | 0.6632 |
| 2nd half | 4728 | 1215 | +0.159 | [+0.001, +0.317] | 0.0970 |
| EURUSD@M15 | 1541 | 1443 | +0.119 | [-0.031, +0.269] | 0.1924 |
| EURUSD@M5 | 1905 | 1749 | +0.148 | [-0.060, +0.357] | 0.2405 |
| GBPUSD@M15 | 1594 | 1476 | -0.007 | [-0.169, +0.155] | 0.9399 |
| GBPUSD@M5 | 1943 | 1767 | +0.172 | [-0.054, +0.397] | 0.2101 |
| XAUUSD@M15 | 1101 | 1080 | -0.012 | [-0.140, +0.116] | 0.8804 |
| XAUUSD@M5 | 1363 | 1331 | +0.138 | [-0.048, +0.324] | 0.2230 |

Reached 1.0 ATR: 80% of events vs 79% baseline (excess +0.007, 90% CI [-0.002, +0.015]).
FDR: p 0.1454, BH q 0.3673 over 48 tests (every formation ever tested, the untested at p = 1).
Detected on 16137 bars of 3039939; 9447 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 63 s._
