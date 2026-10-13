# disc_xagusd_h4_252699_up01 · REJECTED

A tight range (1.1 ATR high to low) over 12 bars, before a 2-ATR move up within 6 bars (XAGUSD H4) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XAGUSD × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.01 R, 90% CI top +0.05 < 0.1; as a trade -0.28R after costs on 1833

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1050 | 1050 | -0.014 | [-0.076, +0.047] | 0.7022 |
| high | 356 | 356 | +0.039 | [-0.065, +0.142] | 0.5381 |
| low | 412 | 412 | -0.088 | [-0.188, +0.011] | 0.1428 |
| mid | 282 | 282 | +0.027 | [-0.092, +0.147] | 0.7057 |
| long | 1050 | 1050 | -0.014 | [-0.076, +0.047] | 0.7022 |
| 1st half | 525 | 525 | +0.003 | [-0.083, +0.090] | 0.9480 |
| 2nd half | 525 | 525 | -0.032 | [-0.120, +0.056] | 0.5484 |
| XAGUSD@H4 | 1050 | 1050 | -0.014 | [-0.076, +0.047] | 0.7022 |

Target before stop: 19% of events vs 19% baseline (excess -0.001, 90% CI [-0.021, +0.019]).
FDR: p 0.7022, BH q 1.0000 over 433 tests (every formation ever tested, the untested at p = 1).
Detected on 4701 bars of 17134; 1050 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1833 trades, E -0.276R, 90% CI [-0.316, -0.236], PF 0.55, total -506.4R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAGUSD@H4 | 1833 | -506.4 | 0.55 | 0 | ok |

_Run time 5 s._
