# xauusd_swing_level_hold · REJECTED

Gold holds a prior swing level with EMA 9/21 aligned (continuation). Claim: with the detected side, 1.0 ATR within 30 bars.
Tracks: XAUUSD × M1, M5. Tested 2026-10-16, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.01 R, 90% CI top -0.00 < 0.1; as a trade -0.60R after costs on 59235

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 49203 | 2589 | -0.012 | [-0.020, -0.004] | 0.0120 |
| high | 16249 | 2317 | -0.011 | [-0.024, +0.002] | 0.1727 |
| low | 18074 | 2203 | -0.014 | [-0.027, -0.002] | 0.0605 |
| mid | 14880 | 2434 | -0.010 | [-0.024, +0.004] | 0.2464 |
| long | 24946 | 2587 | -0.012 | [-0.023, -0.001] | 0.0629 |
| short | 24257 | 2585 | -0.011 | [-0.022, -0.001] | 0.0821 |
| 1st half | 24601 | 1282 | -0.022 | [-0.033, -0.011] | 0.0008 |
| 2nd half | 24602 | 1308 | -0.001 | [-0.012, +0.010] | 0.8484 |
| XAUUSD@M1 | 40168 | 2589 | -0.009 | [-0.017, -0.000] | 0.0924 |
| XAUUSD@M5 | 9035 | 2559 | -0.025 | [-0.044, -0.007] | 0.0212 |

Target before stop: 49% of events vs 50% baseline (excess -0.005, 90% CI [-0.009, -0.002]).
FDR: p 0.0120, BH q 0.1450 over 569 tests (every formation ever tested, the untested at p = 1).
Detected on 65471 bars of 4690136; 49203 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 59235 trades, E -0.595R, 90% CI [-0.605, -0.586], PF 0.25, total -35249.5R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M1 | 47920 | -31105.6 | 0.21 | 2537 | ok |
| XAUUSD@M5 | 11315 | -4143.8 | 0.449 | 33 | ok |

_Run time 111 s._
