# eia_wednesday_intraday_momentum · REJECTED

EIA announcement intraday momentum in crude oil (continuation). Claim: with the detected side, 1.0 ATR within 11 bars.
Tracks: XTIUSD × M30. Tested 2026-10-30, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.07 R, 90% CI top +0.01 < 0.1; as a trade -0.30R after costs on 406

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 437 | 437 | -0.071 | [-0.150, +0.007] | 0.1357 |
| high | 130 | 130 | -0.048 | [-0.193, +0.097] | 0.5848 |
| low | 180 | 180 | -0.048 | [-0.171, +0.075] | 0.5218 |
| mid | 127 | 127 | -0.128 | [-0.275, +0.018] | 0.1492 |
| long | 207 | 207 | -0.007 | [-0.122, +0.108] | 0.9222 |
| short | 230 | 230 | -0.129 | [-0.237, -0.021] | 0.0490 |
| 1st half | 218 | 218 | -0.031 | [-0.143, +0.080] | 0.6438 |
| 2nd half | 219 | 219 | -0.111 | [-0.222, +0.000] | 0.1001 |
| XTIUSD@M30 | 437 | 437 | -0.071 | [-0.150, +0.007] | 0.1357 |

Target before stop: 46% of events vs 50% baseline (excess -0.037, 90% CI [-0.076, +0.003]).
FDR: p 0.1357, BH q 0.4982 over 624 tests (every formation ever tested, the untested at p = 1).
Detected on 437 bars of 102331; 437 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 406 trades, E -0.298R, 90% CI [-0.375, -0.222], PF 0.51, total -121.1R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XTIUSD@M30 | 406 | -121.1 | 0.508 | 33 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 5 s._
