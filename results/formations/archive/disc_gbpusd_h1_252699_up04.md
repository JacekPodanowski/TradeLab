# disc_gbpusd_h1_252699_up04 · REJECTED

A steady fall of 2.4 ATR over 12 bars, before a 2-ATR move up within 6 bars (GBPUSD H1) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: GBPUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: doesn't pay: excess +0.05 R (q 0.340), but as a trade -0.07R after costs, 90% CI top -0.03 < 0 on 2523

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1752 | 1421 | +0.053 | [+0.004, +0.101] | 0.0759 |
| high | 548 | 473 | +0.028 | [-0.057, +0.113] | 0.5892 |
| low | 674 | 590 | +0.087 | [+0.007, +0.166] | 0.0728 |
| mid | 530 | 459 | +0.034 | [-0.055, +0.123] | 0.5268 |
| long | 1752 | 1421 | +0.053 | [+0.004, +0.101] | 0.0759 |
| 1st half | 876 | 709 | +0.011 | [-0.057, +0.080] | 0.7835 |
| 2nd half | 876 | 712 | +0.094 | [+0.024, +0.163] | 0.0266 |
| GBPUSD@H1 | 1752 | 1421 | +0.053 | [+0.004, +0.101] | 0.0759 |

Target before stop: 22% of events vs 20% baseline (excess +0.015, 90% CI [-0.001, +0.030]).
FDR: p 0.0759, BH q 0.3403 over 315 tests (every formation ever tested, the untested at p = 1).
Detected on 4621 bars of 68977; 1752 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 2523 trades, E -0.072R, 90% CI [-0.111, -0.032], PF 0.88, total -180.9R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| GBPUSD@H1 | 2523 | -180.9 | 0.877 | 1 | ok |

_Run time 5 s._
