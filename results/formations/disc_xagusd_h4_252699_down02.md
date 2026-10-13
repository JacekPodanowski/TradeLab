# disc_xagusd_h4_252699_down02 · REJECTED

A tight range (1.5 ATR high to low) over 12 bars, before a 2-ATR move down within 6 bars (XAGUSD H4) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XAGUSD × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.03 R, 90% CI top +0.09 < 0.1; as a trade -0.50R after costs on 2053

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1085 | 1085 | +0.031 | [-0.029, +0.091] | 0.3902 |
| high | 367 | 367 | -0.020 | [-0.113, +0.074] | 0.7309 |
| low | 434 | 434 | +0.018 | [-0.081, +0.116] | 0.7692 |
| mid | 284 | 284 | +0.118 | [-0.006, +0.243] | 0.1177 |
| short | 1085 | 1085 | +0.031 | [-0.029, +0.091] | 0.3902 |
| 1st half | 542 | 542 | +0.055 | [-0.029, +0.139] | 0.2785 |
| 2nd half | 543 | 543 | +0.008 | [-0.079, +0.094] | 0.8832 |
| XAGUSD@H4 | 1085 | 1085 | +0.031 | [-0.029, +0.091] | 0.3902 |

Target before stop: 20% of events vs 19% baseline (excess +0.012, 90% CI [-0.008, +0.032]).
FDR: p 0.3902, BH q 0.8337 over 433 tests (every formation ever tested, the untested at p = 1).
Detected on 5004 bars of 17134; 1085 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 2053 trades, E -0.497R, 90% CI [-0.539, -0.455], PF 0.41, total -1020.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAGUSD@H4 | 2053 | -1020.3 | 0.409 | 63 | ok |

_Run time 5 s._
