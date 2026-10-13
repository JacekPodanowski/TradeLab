# disc_ethusd_h1_252699_up03 · REJECTED

A steady fall of 2.3 ATR over 12 bars, before a 2-ATR move up within 6 bars (ETHUSD H1) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: ETHUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.04 R, 90% CI top -0.00 < 0.1; as a trade -0.34R after costs on 3202

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2163 | 1483 | -0.042 | [-0.083, -0.001] | 0.0905 |
| high | 736 | 529 | +0.001 | [-0.068, +0.070] | 0.9824 |
| low | 852 | 617 | -0.071 | [-0.139, -0.003] | 0.0845 |
| mid | 575 | 448 | -0.055 | [-0.131, +0.021] | 0.2345 |
| long | 2163 | 1483 | -0.042 | [-0.083, -0.001] | 0.0905 |
| 1st half | 1081 | 752 | -0.048 | [-0.107, +0.011] | 0.1802 |
| 2nd half | 1082 | 731 | -0.037 | [-0.094, +0.021] | 0.2944 |
| ETHUSD@H1 | 2163 | 1483 | -0.042 | [-0.083, -0.001] | 0.0905 |

Target before stop: 14% of events vs 17% baseline (excess -0.030, 90% CI [-0.042, -0.017]).
FDR: p 0.0905, BH q 0.4314 over 481 tests (every formation ever tested, the untested at p = 1).
Detected on 7012 bars of 58022; 2163 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 3202 trades, E -0.336R, 90% CI [-0.369, -0.304], PF 0.49, total -1077.5R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| ETHUSD@H1 | 3202 | -1077.5 | 0.487 | 12 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |

_Run time 5 s._
