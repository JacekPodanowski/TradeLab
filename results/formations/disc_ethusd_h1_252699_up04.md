# disc_ethusd_h1_252699_up04 · REJECTED

A steady rise of 2.7 ATR over 12 bars, before a 2-ATR move up within 6 bars (ETHUSD H1) (continuation). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: ETHUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.02 R, 90% CI top +0.06 < 0.1; as a trade -0.28R after costs on 2173

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1801 | 1337 | +0.018 | [-0.028, +0.065] | 0.5204 |
| high | 656 | 498 | -0.010 | [-0.081, +0.061] | 0.8194 |
| low | 625 | 495 | +0.015 | [-0.068, +0.099] | 0.7608 |
| mid | 520 | 431 | +0.057 | [-0.030, +0.143] | 0.2797 |
| long | 1801 | 1337 | +0.018 | [-0.028, +0.065] | 0.5204 |
| 1st half | 900 | 664 | -0.053 | [-0.121, +0.015] | 0.1994 |
| 2nd half | 901 | 673 | +0.089 | [+0.025, +0.152] | 0.0214 |
| ETHUSD@H1 | 1801 | 1337 | +0.018 | [-0.028, +0.065] | 0.5204 |

Target before stop: 19% of events vs 17% baseline (excess +0.028, 90% CI [+0.013, +0.043]).
FDR: p 0.5204, BH q 0.9255 over 481 tests (every formation ever tested, the untested at p = 1).
Detected on 5786 bars of 58022; 1801 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 2173 trades, E -0.281R, 90% CI [-0.319, -0.243], PF 0.55, total -610.7R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| ETHUSD@H1 | 2173 | -610.7 | 0.55 | 13 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |

_Run time 4 s._
