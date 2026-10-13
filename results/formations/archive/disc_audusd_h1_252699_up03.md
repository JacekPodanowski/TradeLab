# disc_audusd_h1_252699_up03 · REJECTED

A tight range (1.0 ATR high to low) over 12 bars, before a 2-ATR move up within 6 bars (AUDUSD H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: AUDUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.02 R, 90% CI top +0.06 < 0.1; as a trade -0.10R after costs on 3322

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2746 | 2033 | +0.024 | [-0.015, +0.063] | 0.3075 |
| high | 708 | 585 | +0.028 | [-0.047, +0.103] | 0.5379 |
| low | 1210 | 958 | +0.033 | [-0.026, +0.093] | 0.3520 |
| mid | 828 | 729 | +0.007 | [-0.063, +0.076] | 0.8772 |
| long | 2746 | 2033 | +0.024 | [-0.015, +0.063] | 0.3075 |
| 1st half | 1373 | 1010 | +0.022 | [-0.032, +0.077] | 0.5020 |
| 2nd half | 1373 | 1023 | +0.026 | [-0.029, +0.081] | 0.4406 |
| AUDUSD@H1 | 2746 | 2033 | +0.024 | [-0.015, +0.063] | 0.3075 |

Target before stop: 20% of events vs 18% baseline (excess +0.017, 90% CI [+0.004, +0.029]).
FDR: p 0.3075, BH q 0.7838 over 448 tests (every formation ever tested, the untested at p = 1).
Detected on 6810 bars of 68978; 2746 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 3322 trades, E -0.105R, 90% CI [-0.139, -0.071], PF 0.83, total -348.1R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| AUDUSD@H1 | 3322 | -348.1 | 0.825 | 7 | ok |

_Run time 5 s._
