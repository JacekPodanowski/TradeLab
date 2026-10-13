# disc_ger40_h1_252699_down03 · REJECTED

A steady rise of 2.3 ATR over 12 bars, before a 2-ATR move down within 6 bars (GER40 H1) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: GER40 × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.02 R, 90% CI top +0.02 < 0.1; as a trade -0.12R after costs on 3199

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2241 | 1652 | -0.024 | [-0.065, +0.017] | 0.3386 |
| high | 704 | 554 | -0.098 | [-0.168, -0.028] | 0.0215 |
| low | 852 | 689 | +0.031 | [-0.036, +0.099] | 0.4449 |
| mid | 685 | 569 | -0.016 | [-0.092, +0.060] | 0.7313 |
| short | 2241 | 1652 | -0.024 | [-0.065, +0.017] | 0.3386 |
| 1st half | 1120 | 823 | -0.032 | [-0.089, +0.025] | 0.3539 |
| 2nd half | 1121 | 829 | -0.015 | [-0.074, +0.043] | 0.6659 |
| GER40@H1 | 2241 | 1652 | -0.024 | [-0.065, +0.017] | 0.3386 |

Target before stop: 18% of events vs 20% baseline (excess -0.014, 90% CI [-0.027, -0.001]).
FDR: p 0.3386, BH q - over 413 tests (every formation ever tested, the untested at p = 1).
Detected on 6948 bars of 64373; 2241 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 3199 trades, E -0.124R, 90% CI [-0.157, -0.090], PF 0.79, total -395.4R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| GER40@H1 | 3199 | -395.4 | 0.788 | 11 | ok |

_Run time 7 s._
