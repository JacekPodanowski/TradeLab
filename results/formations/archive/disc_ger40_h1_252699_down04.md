# disc_ger40_h1_252699_down04 · REJECTED

A steady fall of 2.0 ATR over 12 bars, before a 2-ATR move down within 6 bars (GER40 H1) (continuation). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: GER40 × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.05 R, 90% CI top +0.10 < 0.1; as a trade -0.08R after costs on 3039

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2369 | 1709 | +0.053 | [+0.010, +0.096] | 0.0408 |
| high | 762 | 592 | +0.099 | [+0.024, +0.174] | 0.0300 |
| low | 892 | 703 | +0.008 | [-0.060, +0.077] | 0.8397 |
| mid | 715 | 592 | +0.061 | [-0.018, +0.140] | 0.2048 |
| short | 2369 | 1709 | +0.053 | [+0.010, +0.096] | 0.0408 |
| 1st half | 1184 | 859 | +0.056 | [-0.005, +0.116] | 0.1300 |
| 2nd half | 1185 | 851 | +0.051 | [-0.010, +0.112] | 0.1693 |
| GER40@H1 | 2369 | 1709 | +0.053 | [+0.010, +0.096] | 0.0408 |

Target before stop: 23% of events vs 20% baseline (excess +0.032, 90% CI [+0.017, +0.046]).
FDR: p 0.0408, BH q 0.2757 over 413 tests (every formation ever tested, the untested at p = 1).
Detected on 7605 bars of 64373; 2369 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 3039 trades, E -0.085R, 90% CI [-0.122, -0.048], PF 0.86, total -257.7R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| GER40@H1 | 3039 | -257.7 | 0.858 | 10 | ok |

_Run time 7 s._
