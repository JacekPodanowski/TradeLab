# disc_audusd_h1_252699_down07 · REJECTED

A steady fall of 3.2 ATR over 12 bars, before a 2-ATR move down within 6 bars (AUDUSD H1) (continuation). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: AUDUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.07 R, 90% CI top -0.01 < 0.1; as a trade -0.11R after costs on 1599

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1342 | 1133 | -0.065 | [-0.118, -0.013] | 0.0417 |
| high | 498 | 429 | -0.063 | [-0.148, +0.021] | 0.2167 |
| low | 405 | 373 | -0.165 | [-0.262, -0.069] | 0.0049 |
| mid | 439 | 394 | +0.025 | [-0.071, +0.120] | 0.6713 |
| short | 1342 | 1133 | -0.065 | [-0.118, -0.013] | 0.0417 |
| 1st half | 671 | 561 | -0.060 | [-0.136, +0.015] | 0.1898 |
| 2nd half | 671 | 572 | -0.070 | [-0.144, +0.003] | 0.1171 |
| AUDUSD@H1 | 1342 | 1133 | -0.065 | [-0.118, -0.013] | 0.0417 |

Target before stop: 18% of events vs 18% baseline (excess -0.005, 90% CI [-0.022, +0.012]).
FDR: p 0.0417, BH q 0.2901 over 448 tests (every formation ever tested, the untested at p = 1).
Detected on 3590 bars of 68978; 1342 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1599 trades, E -0.108R, 90% CI [-0.158, -0.058], PF 0.82, total -173.0R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| AUDUSD@H1 | 1599 | -173.0 | 0.816 | 0 | ok |

_Run time 5 s._
