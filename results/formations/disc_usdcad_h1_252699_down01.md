# disc_usdcad_h1_252699_down01 · REJECTED

A tight range (0.9 ATR high to low) over 12 bars, before a 2-ATR move down within 6 bars (USDCAD H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: USDCAD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.05 R, 90% CI top +0.08 < 0.1; as a trade -0.12R after costs on 4546

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 3397 | 2145 | +0.048 | [+0.014, +0.081] | 0.0184 |
| high | 864 | 657 | +0.065 | [-0.002, +0.132] | 0.1082 |
| low | 1540 | 1085 | +0.071 | [+0.020, +0.122] | 0.0217 |
| mid | 993 | 768 | -0.003 | [-0.065, +0.058] | 0.9271 |
| short | 3397 | 2145 | +0.048 | [+0.014, +0.081] | 0.0184 |
| 1st half | 1698 | 1072 | +0.047 | [-0.000, +0.094] | 0.1028 |
| 2nd half | 1699 | 1074 | +0.049 | [+0.002, +0.096] | 0.0888 |
| USDCAD@H1 | 3397 | 2145 | +0.048 | [+0.014, +0.081] | 0.0184 |

Target before stop: 18% of events vs 17% baseline (excess +0.011, 90% CI [+0.001, +0.022]).
FDR: p 0.0184, BH q 0.1811 over 465 tests (every formation ever tested, the untested at p = 1).
Detected on 11002 bars of 68977; 3397 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 4546 trades, E -0.120R, 90% CI [-0.149, -0.091], PF 0.80, total -545.5R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| USDCAD@H1 | 4546 | -545.5 | 0.802 | 1 | ok |

_Run time 7 s._
