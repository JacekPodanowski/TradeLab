# disc_ethusd_h1_252699_down04 · REJECTED

A steady fall of 2.9 ATR over 12 bars, before a 2-ATR move down within 6 bars (ETHUSD H1) (continuation). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: ETHUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.04 R, 90% CI top +0.09 < 0.1; as a trade -0.34R after costs on 2205

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1654 | 1250 | +0.038 | [-0.013, +0.090] | 0.2221 |
| high | 601 | 470 | -0.003 | [-0.085, +0.080] | 0.9572 |
| low | 612 | 490 | +0.078 | [-0.012, +0.167] | 0.1523 |
| mid | 441 | 364 | +0.040 | [-0.060, +0.140] | 0.5081 |
| short | 1654 | 1250 | +0.038 | [-0.013, +0.090] | 0.2221 |
| 1st half | 827 | 625 | +0.058 | [-0.018, +0.135] | 0.2109 |
| 2nd half | 827 | 625 | +0.018 | [-0.051, +0.088] | 0.6627 |
| ETHUSD@H1 | 1654 | 1250 | +0.038 | [-0.013, +0.090] | 0.2221 |

Target before stop: 24% of events vs 20% baseline (excess +0.043, 90% CI [+0.026, +0.060]).
FDR: p 0.2221, BH q 0.6618 over 481 tests (every formation ever tested, the untested at p = 1).
Detected on 5324 bars of 58022; 1654 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 2205 trades, E -0.341R, 90% CI [-0.390, -0.292], PF 0.54, total -751.9R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| ETHUSD@H1 | 2205 | -751.9 | 0.542 | 279 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |

_Run time 5 s._
