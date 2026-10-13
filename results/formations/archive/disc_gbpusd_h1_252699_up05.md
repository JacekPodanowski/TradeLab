# disc_gbpusd_h1_252699_up05 · REJECTED

A steady rise of 2.1 ATR over 12 bars, before a 2-ATR move up within 6 bars (GBPUSD H1) (continuation). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: GBPUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.00 R, 90% CI top +0.04 < 0.1; as a trade -0.12R after costs on 2433

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2021 | 1555 | -0.004 | [-0.049, +0.041] | 0.8828 |
| high | 611 | 499 | +0.069 | [-0.013, +0.151] | 0.1688 |
| low | 786 | 651 | -0.039 | [-0.111, +0.034] | 0.3798 |
| mid | 624 | 544 | -0.031 | [-0.110, +0.047] | 0.5088 |
| long | 2021 | 1555 | -0.004 | [-0.049, +0.041] | 0.8828 |
| 1st half | 1010 | 782 | -0.019 | [-0.084, +0.045] | 0.6183 |
| 2nd half | 1011 | 773 | +0.011 | [-0.052, +0.074] | 0.7664 |
| GBPUSD@H1 | 2021 | 1555 | -0.004 | [-0.049, +0.041] | 0.8828 |

Target before stop: 20% of events vs 19% baseline (excess +0.005, 90% CI [-0.009, +0.020]).
FDR: p 0.8828, BH q - over 315 tests (every formation ever tested, the untested at p = 1).
Detected on 5824 bars of 68977; 2021 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 2433 trades, E -0.121R, 90% CI [-0.160, -0.082], PF 0.80, total -294.5R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| GBPUSD@H1 | 2433 | -294.5 | 0.796 | 4 | ok |

_Run time 5 s._
