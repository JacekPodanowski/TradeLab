# disc_gbpusd_h1_252699_down02 · REJECTED

A tight range (1.5 ATR high to low) over 12 bars, before a 2-ATR move down within 6 bars (GBPUSD H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: GBPUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.00 R, 90% CI top +0.04 < 0.1; as a trade -0.09R after costs on 3431

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2507 | 1835 | +0.001 | [-0.039, +0.041] | 0.9554 |
| high | 718 | 570 | -0.114 | [-0.186, -0.042] | 0.0093 |
| low | 1006 | 802 | +0.027 | [-0.039, +0.093] | 0.4974 |
| mid | 783 | 669 | +0.074 | [+0.002, +0.146] | 0.0911 |
| short | 2507 | 1835 | +0.001 | [-0.039, +0.041] | 0.9554 |
| 1st half | 1253 | 918 | -0.014 | [-0.071, +0.043] | 0.6833 |
| 2nd half | 1254 | 917 | +0.017 | [-0.040, +0.074] | 0.6283 |
| GBPUSD@H1 | 2507 | 1835 | +0.001 | [-0.039, +0.041] | 0.9554 |

Target before stop: 20% of events vs 20% baseline (excess +0.002, 90% CI [-0.011, +0.015]).
FDR: p 0.9554, BH q 1.0000 over 315 tests (every formation ever tested, the untested at p = 1).
Detected on 7311 bars of 68977; 2507 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 3431 trades, E -0.088R, 90% CI [-0.123, -0.053], PF 0.85, total -301.7R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| GBPUSD@H1 | 3431 | -301.7 | 0.853 | 4 | ok |

_Run time 6 s._
