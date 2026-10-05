# nfp_first15_continuation · REJECTED

The first 15 minutes after the US jobs report set the direction (continuation). Claim: with the detected side, 0.5 ATR within 4h.
Tracks: EURUSD, GBPUSD, XAUUSD × M15. Tested 2026-10-05, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.00 ATR, 90% CI top +0.09 < 0.1

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only). Day-clustered errors.

| group | events | days | excess ATR | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 192 | 84 | -0.004 | [-0.096, +0.088] | 0.9404 |
| high | 60 | 40 | -0.107 | [-0.242, +0.028] | 0.1912 |
| low | 92 | 61 | +0.091 | [-0.029, +0.212] | 0.2104 |
| mid | 40 | 36 | -0.070 | [-0.213, +0.073] | 0.4146 |
| long | 103 | 47 | -0.016 | [-0.143, +0.110] | 0.8290 |
| short | 89 | 38 | +0.010 | [-0.128, +0.148] | 0.9032 |
| 1st half | 95 | 45 | +0.054 | [-0.032, +0.141] | 0.2965 |
| 2nd half | 97 | 39 | -0.061 | [-0.224, +0.101] | 0.5275 |
| EURUSD@M15 | 67 | 67 | -0.032 | [-0.138, +0.075] | 0.6214 |
| GBPUSD@M15 | 54 | 54 | +0.003 | [-0.131, +0.138] | 0.9673 |
| XAUUSD@M15 | 71 | 71 | +0.016 | [-0.084, +0.117] | 0.7893 |

Reached 0.5 ATR: 28% of events vs 18% baseline (excess +0.102, 90% CI [+0.029, +0.175]).
FDR: p 0.9404, BH q 0.9836 over 91 tests (every formation ever tested, the untested at p = 1).
Detected on 192 bars of 771287; 192 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 24 s._
