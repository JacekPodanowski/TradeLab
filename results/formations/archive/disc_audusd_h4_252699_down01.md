# disc_audusd_h4_252699_down01 · NEEDS_MORE_DATA

A steady rise of 1.7 ATR over 12 bars, before a 2-ATR move down within 6 bars (AUDUSD H4) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: AUDUSD × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.05 R, q 0.630; as a trade -0.04R after costs on 1659

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 981 | 981 | +0.051 | [-0.012, +0.114] | 0.1858 |
| high | 269 | 269 | -0.006 | [-0.125, +0.113] | 0.9314 |
| low | 423 | 423 | +0.049 | [-0.049, +0.148] | 0.4092 |
| mid | 289 | 289 | +0.106 | [-0.009, +0.222] | 0.1303 |
| short | 981 | 981 | +0.051 | [-0.012, +0.114] | 0.1858 |
| 1st half | 490 | 490 | +0.012 | [-0.077, +0.101] | 0.8222 |
| 2nd half | 491 | 491 | +0.090 | [-0.001, +0.180] | 0.1020 |
| AUDUSD@H4 | 981 | 981 | +0.051 | [-0.012, +0.114] | 0.1858 |

Target before stop: 19% of events vs 18% baseline (excess +0.011, 90% CI [-0.010, +0.031]).
FDR: p 0.1858, BH q 0.6301 over 452 tests (every formation ever tested, the untested at p = 1).
Detected on 4172 bars of 17259; 981 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1659 trades, E -0.039R, 90% CI [-0.089, +0.011], PF 0.93, total -64.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| AUDUSD@H4 | 1659 | -64.8 | 0.93 | 2 | ok |

_Run time 5 s._
