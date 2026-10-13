# disc_usdcad_h1_252699_up07 · REJECTED

A steady rise of 3.0 ATR over 12 bars, before a 2-ATR move up within 6 bars (USDCAD H1) (continuation). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: USDCAD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.05 R, 90% CI top +0.02 < 0.1; as a trade -0.14R after costs on 1235

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1052 | 975 | -0.045 | [-0.108, +0.017] | 0.2333 |
| high | 321 | 305 | -0.034 | [-0.146, +0.078] | 0.6202 |
| low | 385 | 364 | -0.099 | [-0.202, +0.005] | 0.1167 |
| mid | 346 | 333 | +0.003 | [-0.109, +0.115] | 0.9621 |
| long | 1052 | 975 | -0.045 | [-0.108, +0.017] | 0.2333 |
| 1st half | 526 | 491 | -0.129 | [-0.216, -0.042] | 0.0149 |
| 2nd half | 526 | 484 | +0.039 | [-0.051, +0.128] | 0.4784 |
| USDCAD@H1 | 1052 | 975 | -0.045 | [-0.108, +0.017] | 0.2333 |

Target before stop: 22% of events vs 20% baseline (excess +0.010, 90% CI [-0.010, +0.031]).
FDR: p 0.2333, BH q 0.6607 over 465 tests (every formation ever tested, the untested at p = 1).
Detected on 2242 bars of 68977; 1052 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1235 trades, E -0.140R, 90% CI [-0.200, -0.081], PF 0.78, total -173.4R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| USDCAD@H1 | 1235 | -173.4 | 0.78 | 0 | ok |

_Run time 5 s._
