# disc_usdcad_h1_252699_up03 · REJECTED

A tight range (1.0 ATR high to low) over 12 bars, before a 2-ATR move up within 6 bars (USDCAD H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: USDCAD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.01 R, 90% CI top +0.02 < 0.1; as a trade -0.10R after costs on 3465

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2785 | 1903 | -0.012 | [-0.048, +0.024] | 0.5922 |
| high | 682 | 543 | -0.016 | [-0.089, +0.057] | 0.7163 |
| low | 1274 | 924 | -0.024 | [-0.078, +0.031] | 0.4726 |
| mid | 829 | 701 | +0.010 | [-0.057, +0.078] | 0.8039 |
| long | 2785 | 1903 | -0.012 | [-0.048, +0.024] | 0.5922 |
| 1st half | 1392 | 961 | -0.014 | [-0.064, +0.036] | 0.6493 |
| 2nd half | 1393 | 942 | -0.010 | [-0.062, +0.043] | 0.7597 |
| USDCAD@H1 | 2785 | 1903 | -0.012 | [-0.048, +0.024] | 0.5922 |

Target before stop: 18% of events vs 19% baseline (excess -0.011, 90% CI [-0.022, +0.001]).
FDR: p 0.5922, BH q 0.9667 over 465 tests (every formation ever tested, the untested at p = 1).
Detected on 8306 bars of 68977; 2785 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 3465 trades, E -0.101R, 90% CI [-0.134, -0.068], PF 0.83, total -350.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| USDCAD@H1 | 3465 | -350.3 | 0.827 | 4 | ok |

_Run time 6 s._
