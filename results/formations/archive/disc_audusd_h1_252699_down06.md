# disc_audusd_h1_252699_down06 · NEEDS_MORE_DATA

A steady rise of 3.6 ATR over 12 bars, before a 2-ATR move down within 6 bars (AUDUSD H1) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: AUDUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.05 R, q 0.598; as a trade -0.03R after costs on 1660

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1151 | 1002 | +0.049 | [-0.009, +0.107] | 0.1645 |
| high | 414 | 369 | +0.004 | [-0.089, +0.096] | 0.9455 |
| low | 376 | 351 | +0.102 | [-0.004, +0.207] | 0.1145 |
| mid | 361 | 333 | +0.046 | [-0.057, +0.149] | 0.4633 |
| short | 1151 | 1002 | +0.049 | [-0.009, +0.107] | 0.1645 |
| 1st half | 575 | 502 | +0.024 | [-0.056, +0.104] | 0.6222 |
| 2nd half | 576 | 500 | +0.074 | [-0.010, +0.158] | 0.1482 |
| AUDUSD@H1 | 1151 | 1002 | +0.049 | [-0.009, +0.107] | 0.1645 |

Target before stop: 19% of events vs 19% baseline (excess +0.005, 90% CI [-0.014, +0.024]).
FDR: p 0.1645, BH q 0.5979 over 448 tests (every formation ever tested, the untested at p = 1).
Detected on 3114 bars of 68978; 1151 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1660 trades, E -0.028R, 90% CI [-0.076, +0.020], PF 0.95, total -46.4R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| AUDUSD@H1 | 1660 | -46.4 | 0.949 | 0 | ok |

_Run time 5 s._
