# disc_gbpusd_h1_252699_up02 · REJECTED

A tight range (1.1 ATR high to low) over 12 bars, before a 2-ATR move up within 6 bars (GBPUSD H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: GBPUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.05 < 0.1; as a trade -0.10R after costs on 3641

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2728 | 1965 | +0.009 | [-0.029, +0.048] | 0.6863 |
| high | 755 | 606 | +0.016 | [-0.054, +0.087] | 0.7007 |
| low | 1137 | 900 | -0.000 | [-0.061, +0.061] | 0.9976 |
| mid | 836 | 693 | +0.016 | [-0.052, +0.085] | 0.6995 |
| long | 2728 | 1965 | +0.009 | [-0.029, +0.048] | 0.6863 |
| 1st half | 1364 | 974 | +0.005 | [-0.049, +0.060] | 0.8784 |
| 2nd half | 1364 | 992 | +0.014 | [-0.040, +0.068] | 0.6751 |
| GBPUSD@H1 | 2728 | 1965 | +0.009 | [-0.029, +0.048] | 0.6863 |

Target before stop: 20% of events vs 19% baseline (excess +0.010, 90% CI [-0.002, +0.023]).
FDR: p 0.6863, BH q 0.9708 over 315 tests (every formation ever tested, the untested at p = 1).
Detected on 7819 bars of 68977; 2728 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 3641 trades, E -0.104R, 90% CI [-0.137, -0.072], PF 0.83, total -380.4R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| GBPUSD@H1 | 3641 | -380.4 | 0.826 | 0 | ok |

_Run time 6 s._
