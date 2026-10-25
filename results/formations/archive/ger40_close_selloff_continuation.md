# ger40_close_selloff_continuation · REJECTED

German-close sell-off continues into the US afternoon (continuation). Claim: with the detected side, 1.0 ATR within 16 bars.
Tracks: GER40 × M15. Tested 2026-10-25, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.04 R, 90% CI top +0.07 < 0.1; as a trade -0.15R after costs on 267

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 226 | 226 | -0.038 | [-0.146, +0.070] | 0.5603 |
| high | 164 | 164 | +0.064 | [-0.063, +0.191] | 0.4023 |
| low | 14 | 14 | -0.704 | [-1.048, -0.361] | 0.0030 |
| mid | 48 | 48 | -0.194 | [-0.429, +0.040] | 0.1706 |
| short | 226 | 226 | -0.038 | [-0.146, +0.070] | 0.5603 |
| 1st half | 113 | 113 | -0.022 | [-0.177, +0.134] | 0.8179 |
| 2nd half | 113 | 113 | -0.055 | [-0.207, +0.098] | 0.5525 |
| GER40@M15 | 226 | 226 | -0.038 | [-0.146, +0.070] | 0.5603 |

Target before stop: 45% of events vs 44% baseline (excess +0.008, 90% CI [-0.047, +0.063]).
FDR: p 0.5603, BH q 0.9231 over 608 tests (every formation ever tested, the untested at p = 1).
Detected on 369 bars of 254655; 226 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 267 trades, E -0.145R, 90% CI [-0.243, -0.048], PF 0.74, total -38.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| GER40@M15 | 267 | -38.8 | 0.74 | 0 | ok |

_Run time 7 s._
