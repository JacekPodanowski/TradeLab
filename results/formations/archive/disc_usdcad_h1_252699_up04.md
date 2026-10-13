# disc_usdcad_h1_252699_up04 · REJECTED

A tight range (1.0 ATR high to low) over 12 bars, before a 2-ATR move up within 6 bars (USDCAD H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: USDCAD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.05 R, 90% CI top +0.09 < 0.1; as a trade -0.07R after costs on 2596

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2331 | 1879 | +0.052 | [+0.010, +0.094] | 0.0437 |
| high | 596 | 517 | +0.092 | [+0.009, +0.174] | 0.0676 |
| low | 1043 | 880 | +0.035 | [-0.028, +0.099] | 0.3556 |
| mid | 692 | 638 | +0.042 | [-0.035, +0.119] | 0.3681 |
| long | 2331 | 1879 | +0.052 | [+0.010, +0.094] | 0.0437 |
| 1st half | 1165 | 935 | +0.021 | [-0.039, +0.081] | 0.5637 |
| 2nd half | 1166 | 945 | +0.082 | [+0.023, +0.142] | 0.0226 |
| USDCAD@H1 | 2331 | 1879 | +0.052 | [+0.010, +0.094] | 0.0437 |

Target before stop: 22% of events vs 20% baseline (excess +0.016, 90% CI [+0.002, +0.029]).
FDR: p 0.0437, BH q 0.2893 over 465 tests (every formation ever tested, the untested at p = 1).
Detected on 4669 bars of 68977; 2331 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 2596 trades, E -0.072R, 90% CI [-0.112, -0.033], PF 0.88, total -187.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| USDCAD@H1 | 2596 | -187.8 | 0.877 | 1 | ok |

_Run time 6 s._
