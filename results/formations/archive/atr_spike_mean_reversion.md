# atr_spike_mean_reversion · REJECTED

Volatility spike, partial fade of the shock (reversal). Claim: with the detected side, 0.5 ATR within 2d.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, BTCUSD × H4. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.29 ATR, 90% CI top +0.03 < 0.1

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only). Day-clustered errors.

| group | events | days | excess ATR | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 141 | 128 | -0.291 | [-0.610, +0.028] | 0.1336 |
| high | 105 | 95 | -0.099 | [-0.419, +0.222] | 0.6100 |
| low | 8 | 8 | -1.165 | [-2.729, +0.399] | 0.2010 |
| mid | 28 | 28 | -0.762 | [-1.682, +0.158] | 0.1700 |
| long | 83 | 78 | -0.069 | [-0.510, +0.371] | 0.7938 |
| short | 58 | 56 | -0.608 | [-1.092, -0.124] | 0.0403 |
| 1st half | 70 | 64 | -0.233 | [-0.651, +0.184] | 0.3539 |
| 2nd half | 71 | 64 | -0.348 | [-0.839, +0.144] | 0.2425 |
| BTCUSD@H4 | 64 | 62 | -0.405 | [-0.893, +0.082] | 0.1701 |
| EURUSD@H4 | 14 | 14 | +0.124 | [-1.119, +1.366] | 0.8627 |
| GBPUSD@H4 | 15 | 15 | -1.049 | [-2.187, +0.089] | 0.1267 |
| NAS100@H4 | 25 | 24 | -0.038 | [-0.718, +0.642] | 0.9244 |
| XAUUSD@H4 | 23 | 23 | -0.005 | [-0.803, +0.792] | 0.9910 |

Reached 0.5 ATR: 76% of events vs 76% baseline (excess +0.003, 90% CI [-0.054, +0.060]).
FDR: p 0.1336, BH q 0.3461 over 50 tests (every formation ever tested, the untested at p = 1).
Detected on 152 bars of 79930; 141 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 43 s._
