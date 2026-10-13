# disc_usdjpy_h1_252699_up03 · REJECTED

A steady fall of 1.9 ATR over 12 bars, before a 2-ATR move up within 6 bars (USDJPY H1) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: USDJPY × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.04 R, 90% CI top -0.00 < 0.1; as a trade -0.11R after costs on 3364

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2405 | 1690 | -0.042 | [-0.081, -0.003] | 0.0771 |
| high | 727 | 554 | -0.024 | [-0.095, +0.047] | 0.5743 |
| low | 965 | 730 | -0.021 | [-0.083, +0.041] | 0.5744 |
| mid | 713 | 583 | -0.089 | [-0.162, -0.016] | 0.0456 |
| long | 2405 | 1690 | -0.042 | [-0.081, -0.003] | 0.0771 |
| 1st half | 1202 | 844 | -0.057 | [-0.112, -0.001] | 0.0912 |
| 2nd half | 1203 | 847 | -0.028 | [-0.083, +0.028] | 0.4163 |
| USDJPY@H1 | 2405 | 1690 | -0.042 | [-0.081, -0.003] | 0.0771 |

Target before stop: 16% of events vs 18% baseline (excess -0.016, 90% CI [-0.028, -0.003]).
FDR: p 0.0771, BH q 0.3511 over 329 tests (every formation ever tested, the untested at p = 1).
Detected on 7390 bars of 68978; 2405 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 3364 trades, E -0.113R, 90% CI [-0.147, -0.080], PF 0.81, total -381.0R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| USDJPY@H1 | 3364 | -381.0 | 0.807 | 4 | ok |

_Run time 6 s._
