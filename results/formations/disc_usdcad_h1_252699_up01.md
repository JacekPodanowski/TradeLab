# disc_usdcad_h1_252699_up01 · REJECTED

A tight range (0.9 ATR high to low) over 12 bars, before a 2-ATR move up within 6 bars (USDCAD H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: USDCAD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.03 R, 90% CI top +0.01 < 0.1; as a trade -0.12R after costs on 3945

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 3222 | 2095 | -0.026 | [-0.061, +0.008] | 0.2021 |
| high | 824 | 632 | +0.003 | [-0.065, +0.071] | 0.9379 |
| low | 1467 | 1047 | -0.052 | [-0.103, -0.000] | 0.0994 |
| mid | 931 | 751 | -0.013 | [-0.075, +0.049] | 0.7329 |
| long | 3222 | 2095 | -0.026 | [-0.061, +0.008] | 0.2021 |
| 1st half | 1611 | 1037 | -0.033 | [-0.082, +0.016] | 0.2663 |
| 2nd half | 1611 | 1058 | -0.020 | [-0.068, +0.028] | 0.4911 |
| USDCAD@H1 | 3222 | 2095 | -0.026 | [-0.061, +0.008] | 0.2021 |

Target before stop: 18% of events vs 19% baseline (excess -0.004, 90% CI [-0.015, +0.007]).
FDR: p 0.2021, BH q 0.6557 over 465 tests (every formation ever tested, the untested at p = 1).
Detected on 10115 bars of 68977; 3222 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 3945 trades, E -0.120R, 90% CI [-0.151, -0.089], PF 0.80, total -474.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| USDCAD@H1 | 3945 | -474.3 | 0.797 | 4 | ok |

_Run time 6 s._
