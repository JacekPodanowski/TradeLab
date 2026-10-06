# ny_sweep_london_range_reversal · REJECTED

New York sweeps the London range, breaks structure back, and reverses (reversal). Claim: with the detected side, 2.0 ATR within 3h.
Tracks: NAS100, XAUUSD, EURUSD × M5. Tested 2026-10-06, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.02 ATR, 90% CI top +0.07 < 0.1

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only). Day-clustered errors.

| group | events | days | excess ATR | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 4931 | 2353 | -0.019 | [-0.105, +0.067] | 0.7175 |
| high | 1897 | 1213 | -0.124 | [-0.246, -0.002] | 0.0956 |
| low | 1493 | 1059 | +0.015 | [-0.160, +0.189] | 0.8901 |
| mid | 1541 | 1165 | +0.077 | [-0.081, +0.236] | 0.4219 |
| long | 2466 | 1676 | -0.018 | [-0.138, +0.102] | 0.8039 |
| short | 2465 | 1677 | -0.020 | [-0.157, +0.118] | 0.8126 |
| 1st half | 2465 | 1168 | +0.024 | [-0.106, +0.153] | 0.7630 |
| 2nd half | 2466 | 1185 | -0.062 | [-0.175, +0.052] | 0.3740 |
| EURUSD@M5 | 1416 | 1345 | -0.135 | [-0.283, +0.014] | 0.1365 |
| NAS100@M5 | 2049 | 1682 | +0.028 | [-0.119, +0.176] | 0.7508 |
| XAUUSD@M5 | 1466 | 1348 | +0.027 | [-0.104, +0.157] | 0.7369 |

Reached 2.0 ATR: 48% of events vs 50% baseline (excess -0.015, 90% CI [-0.027, -0.003]).
FDR: p 0.7175, BH q 0.9194 over 92 tests (every formation ever tested, the untested at p = 1).
Detected on 13974 bars of 2294120; 4931 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 33 s._
