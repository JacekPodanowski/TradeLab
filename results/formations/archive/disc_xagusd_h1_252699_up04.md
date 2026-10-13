# disc_xagusd_h1_252699_up04 · REJECTED

A steady rise of 2.2 ATR over 12 bars, before a 2-ATR move up within 6 bars (XAGUSD H1) (continuation). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XAGUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.04 R, 90% CI top -0.00 < 0.1; as a trade -0.39R after costs on 3053

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2508 | 1796 | -0.040 | [-0.078, -0.002] | 0.0871 |
| high | 801 | 625 | -0.012 | [-0.076, +0.052] | 0.7588 |
| low | 970 | 766 | -0.058 | [-0.120, +0.004] | 0.1254 |
| mid | 737 | 623 | -0.046 | [-0.119, +0.028] | 0.3052 |
| long | 2508 | 1796 | -0.040 | [-0.078, -0.002] | 0.0871 |
| 1st half | 1254 | 908 | -0.039 | [-0.093, +0.016] | 0.2457 |
| 2nd half | 1254 | 889 | -0.041 | [-0.093, +0.012] | 0.2084 |
| XAGUSD@H1 | 2508 | 1796 | -0.040 | [-0.078, -0.002] | 0.0871 |

Target before stop: 18% of events vs 18% baseline (excess -0.000, 90% CI [-0.013, +0.012]).
FDR: p 0.0871, BH q 0.4353 over 429 tests (every formation ever tested, the untested at p = 1).
Detected on 8393 bars of 65500; 2508 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 3053 trades, E -0.391R, 90% CI [-0.419, -0.363], PF 0.41, total -1194.5R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAGUSD@H1 | 3053 | -1194.5 | 0.406 | 2 | ok |

_Run time 6 s._
