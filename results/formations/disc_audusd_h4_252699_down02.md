# disc_audusd_h4_252699_down02 · REJECTED

A tight range (1.5 ATR high to low) over 12 bars, before a 2-ATR move down within 6 bars (AUDUSD H4) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: AUDUSD × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.02 R, 90% CI top +0.08 < 0.1; as a trade -0.07R after costs on 1893

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1151 | 1151 | +0.024 | [-0.035, +0.083] | 0.5040 |
| high | 341 | 341 | +0.061 | [-0.049, +0.171] | 0.3621 |
| low | 470 | 470 | +0.029 | [-0.065, +0.122] | 0.6136 |
| mid | 340 | 340 | -0.020 | [-0.125, +0.086] | 0.7607 |
| short | 1151 | 1151 | +0.024 | [-0.035, +0.083] | 0.5040 |
| 1st half | 575 | 575 | +0.065 | [-0.019, +0.149] | 0.2017 |
| 2nd half | 576 | 576 | -0.017 | [-0.100, +0.065] | 0.7296 |
| AUDUSD@H4 | 1151 | 1151 | +0.024 | [-0.035, +0.083] | 0.5040 |

Target before stop: 20% of events vs 18% baseline (excess +0.015, 90% CI [-0.004, +0.034]).
FDR: p 0.5040, BH q 0.9129 over 452 tests (every formation ever tested, the untested at p = 1).
Detected on 5231 bars of 17259; 1151 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1893 trades, E -0.066R, 90% CI [-0.110, -0.021], PF 0.88, total -124.2R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| AUDUSD@H4 | 1893 | -124.2 | 0.885 | 2 | ok |

_Run time 5 s._
