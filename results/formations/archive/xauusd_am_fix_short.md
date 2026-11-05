# xauusd_am_fix_short · REJECTED

Gold falls into the London AM fix (timing). Claim: with the detected side, 1.0 ATR within 15 bars.
Tracks: XAUUSD × M1. Tested 2026-11-05, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.00 R, 90% CI top +0.04 < 0.1; as a trade -0.76R after costs on 2462

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2578 | 2578 | +0.003 | [-0.030, +0.036] | 0.8795 |
| high | 912 | 912 | +0.036 | [-0.018, +0.091] | 0.2674 |
| low | 887 | 887 | -0.064 | [-0.120, -0.007] | 0.0644 |
| mid | 779 | 779 | +0.040 | [-0.019, +0.099] | 0.2686 |
| short | 2578 | 2578 | +0.003 | [-0.030, +0.036] | 0.8795 |
| 1st half | 1289 | 1289 | -0.011 | [-0.057, +0.036] | 0.6990 |
| 2nd half | 1289 | 1289 | +0.017 | [-0.029, +0.063] | 0.5422 |
| XAUUSD@M1 | 2578 | 2578 | +0.003 | [-0.030, +0.036] | 0.8795 |

Target before stop: 50% of events vs 50% baseline (excess +0.001, 90% CI [-0.015, +0.017]).
FDR: p 0.8795, BH q 1.0000 over 643 tests (every formation ever tested, the untested at p = 1).
Detected on 2578 bars of 3903727; 2578 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 2462 trades, E -0.760R, 90% CI [-0.793, -0.728], PF 0.21, total -1871.7R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M1 | 2462 | -1871.7 | 0.211 | 116 | ok |

_Run time 34 s._
