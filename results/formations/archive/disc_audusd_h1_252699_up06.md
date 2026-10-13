# disc_audusd_h1_252699_up06 · REJECTED

A steady fall of 3.8 ATR over 12 bars, before a 2-ATR move up within 6 bars (AUDUSD H1) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: AUDUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: doesn't pay: excess +0.04 R (q 0.772), but as a trade -0.11R after costs, 90% CI top -0.06 < 0 on 1476

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 991 | 879 | +0.039 | [-0.022, +0.101] | 0.2926 |
| high | 392 | 346 | -0.002 | [-0.097, +0.093] | 0.9719 |
| low | 286 | 272 | +0.108 | [-0.010, +0.226] | 0.1319 |
| mid | 313 | 293 | +0.029 | [-0.083, +0.140] | 0.6720 |
| long | 991 | 879 | +0.039 | [-0.022, +0.101] | 0.2926 |
| 1st half | 495 | 436 | +0.089 | [+0.001, +0.177] | 0.0980 |
| 2nd half | 496 | 443 | -0.010 | [-0.096, +0.077] | 0.8543 |
| AUDUSD@H1 | 991 | 879 | +0.039 | [-0.022, +0.101] | 0.2926 |

Target before stop: 18% of events vs 16% baseline (excess +0.012, 90% CI [-0.007, +0.032]).
FDR: p 0.2926, BH q 0.7720 over 448 tests (every formation ever tested, the untested at p = 1).
Detected on 2535 bars of 68978; 991 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1476 trades, E -0.112R, 90% CI [-0.163, -0.062], PF 0.80, total -165.9R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| AUDUSD@H1 | 1476 | -165.9 | 0.803 | 0 | ok |

_Run time 5 s._
