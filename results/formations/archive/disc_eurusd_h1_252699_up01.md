# disc_eurusd_h1_252699_up01 · REJECTED

A tight range (0.2 ATR high to low) over 12 bars, before a 2-ATR move up within 6 bars (EURUSD H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: EURUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.02 R, 90% CI top +0.01 < 0.1; as a trade -0.12R after costs on 4350

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 3410 | 2209 | -0.018 | [-0.052, +0.015] | 0.3599 |
| high | 892 | 673 | -0.049 | [-0.111, +0.014] | 0.2005 |
| low | 1491 | 1087 | -0.029 | [-0.081, +0.022] | 0.3516 |
| mid | 1027 | 829 | +0.023 | [-0.037, +0.084] | 0.5253 |
| long | 3410 | 2209 | -0.018 | [-0.052, +0.015] | 0.3599 |
| 1st half | 1705 | 1098 | -0.025 | [-0.072, +0.022] | 0.3830 |
| 2nd half | 1705 | 1112 | -0.012 | [-0.059, +0.035] | 0.6718 |
| EURUSD@H1 | 3410 | 2209 | -0.018 | [-0.052, +0.015] | 0.3599 |

Target before stop: 18% of events vs 18% baseline (excess -0.001, 90% CI [-0.012, +0.009]).
FDR: p 0.3599, BH q 0.7729 over 301 tests (every formation ever tested, the untested at p = 1).
Detected on 11250 bars of 68978; 3410 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 4350 trades, E -0.120R, 90% CI [-0.149, -0.091], PF 0.80, total -521.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| EURUSD@H1 | 4350 | -521.8 | 0.799 | 6 | ok |

_Run time 6 s._
