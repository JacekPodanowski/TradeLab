# disc_audusd_h1_252699_down05 · REJECTED

A tight range (1.1 ATR high to low) over 12 bars, before a 2-ATR move down within 6 bars (AUDUSD H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: AUDUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.00 R, 90% CI top +0.04 < 0.1; as a trade -0.10R after costs on 3154

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2675 | 2018 | +0.000 | [-0.038, +0.038] | 0.9955 |
| high | 712 | 586 | -0.020 | [-0.089, +0.050] | 0.6402 |
| low | 1150 | 924 | -0.004 | [-0.064, +0.056] | 0.9115 |
| mid | 813 | 722 | +0.023 | [-0.046, +0.093] | 0.5785 |
| short | 2675 | 2018 | +0.000 | [-0.038, +0.038] | 0.9955 |
| 1st half | 1337 | 999 | -0.047 | [-0.101, +0.007] | 0.1491 |
| 2nd half | 1338 | 1019 | +0.048 | [-0.006, +0.102] | 0.1472 |
| AUDUSD@H1 | 2675 | 2018 | +0.000 | [-0.038, +0.038] | 0.9955 |

Target before stop: 19% of events vs 19% baseline (excess +0.005, 90% CI [-0.008, +0.017]).
FDR: p 0.9955, BH q 1.0000 over 448 tests (every formation ever tested, the untested at p = 1).
Detected on 6217 bars of 68978; 2675 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 3154 trades, E -0.099R, 90% CI [-0.135, -0.064], PF 0.83, total -313.7R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| AUDUSD@H1 | 3154 | -313.7 | 0.832 | 3 | ok |

_Run time 6 s._
