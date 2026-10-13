# disc_btcusd_h1_252699_up01 · REJECTED

A tight range (0.3 ATR high to low) over 12 bars, before a 2-ATR move up within 6 bars (BTCUSD H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: BTCUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.00 R, 90% CI top +0.03 < 0.1; as a trade -0.27R after costs on 4370

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 3378 | 1980 | -0.001 | [-0.034, +0.032] | 0.9595 |
| high | 1084 | 718 | +0.003 | [-0.052, +0.058] | 0.9297 |
| low | 1415 | 861 | -0.012 | [-0.064, +0.041] | 0.7162 |
| mid | 879 | 655 | +0.011 | [-0.056, +0.078] | 0.7879 |
| long | 3378 | 1980 | -0.001 | [-0.034, +0.032] | 0.9595 |
| 1st half | 1689 | 976 | +0.036 | [-0.012, +0.085] | 0.2179 |
| 2nd half | 1689 | 1004 | -0.038 | [-0.084, +0.007] | 0.1640 |
| BTCUSD@H1 | 3378 | 1980 | -0.001 | [-0.034, +0.032] | 0.9595 |

Target before stop: 16% of events vs 16% baseline (excess -0.005, 90% CI [-0.015, +0.006]).
FDR: p 0.9595, BH q 1.0000 over 341 tests (every formation ever tested, the untested at p = 1).
Detected on 12229 bars of 59557; 3378 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 4370 trades, E -0.270R, 90% CI [-0.296, -0.243], PF 0.55, total -1178.5R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| BTCUSD@H1 | 4370 | -1178.5 | 0.554 | 18 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |

_Run time 6 s._
