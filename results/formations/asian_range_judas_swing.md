# asian_range_judas_swing · NEEDS_MORE_DATA

Asian-range false break at the London open ("Judas swing") (reversal). Claim: with the detected side, 1.0 ATR within 3h.
Tracks: EURUSD, GBPUSD, XAUUSD × M5, M15. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.10 ATR, q 0.814

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour in the year). Day-clustered errors.

| group | events | days | excess ATR | 95% CI | p |
|---|---|---|---|---|---|
| **all** | 9447 | 2426 | +0.103 | [-0.034, +0.240] | 0.1410 |
| high | 2992 | 1243 | +0.207 | [+0.009, +0.405] | 0.0406 |
| low | 3122 | 1301 | -0.071 | [-0.318, +0.175] | 0.5702 |
| mid | 3333 | 1551 | +0.173 | [-0.032, +0.379] | 0.0984 |
| long | 4746 | 1648 | +0.100 | [-0.109, +0.308] | 0.3489 |
| short | 4701 | 1652 | +0.106 | [-0.099, +0.312] | 0.3105 |
| 1st half | 4719 | 1211 | +0.045 | [-0.155, +0.245] | 0.6561 |
| 2nd half | 4728 | 1215 | +0.161 | [-0.028, +0.349] | 0.0942 |
| EURUSD@M15 | 1541 | 1443 | +0.120 | [-0.059, +0.299] | 0.1894 |
| EURUSD@M5 | 1905 | 1749 | +0.144 | [-0.104, +0.392] | 0.2544 |
| GBPUSD@M15 | 1594 | 1476 | -0.008 | [-0.201, +0.185] | 0.9380 |
| GBPUSD@M5 | 1943 | 1767 | +0.174 | [-0.094, +0.443] | 0.2036 |
| XAUUSD@M15 | 1101 | 1080 | -0.011 | [-0.163, +0.142] | 0.8918 |
| XAUUSD@M5 | 1363 | 1331 | +0.146 | [-0.075, +0.368] | 0.1951 |

Reached 1.0 ATR: 80% of events vs 79% baseline (excess +0.007, 95% CI [-0.004, +0.017]).
FDR: p 0.1410, BH q 0.8136 over 35 tests (every formation ever tested, the untested at p = 1).
Detected on 16137 bars of 3039939; 9447 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 122 s._
