# disc_xagusd_h4_252699_up02 · REJECTED

A steady rise of 2.0 ATR over 12 bars, before a 2-ATR move up within 6 bars (XAGUSD H4) (continuation). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XAGUSD × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.08 < 0.1; as a trade -0.23R after costs on 1560

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1001 | 1001 | +0.014 | [-0.049, +0.077] | 0.7163 |
| high | 328 | 328 | +0.081 | [-0.027, +0.190] | 0.2173 |
| low | 385 | 385 | -0.057 | [-0.159, +0.046] | 0.3634 |
| mid | 288 | 288 | +0.031 | [-0.087, +0.149] | 0.6622 |
| long | 1001 | 1001 | +0.014 | [-0.049, +0.077] | 0.7163 |
| 1st half | 500 | 500 | +0.088 | [-0.002, +0.178] | 0.1066 |
| 2nd half | 501 | 501 | -0.060 | [-0.148, +0.028] | 0.2586 |
| XAGUSD@H4 | 1001 | 1001 | +0.014 | [-0.049, +0.077] | 0.7163 |

Target before stop: 20% of events vs 19% baseline (excess +0.010, 90% CI [-0.011, +0.030]).
FDR: p 0.7163, BH q 1.0000 over 433 tests (every formation ever tested, the untested at p = 1).
Detected on 4499 bars of 17134; 1001 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1560 trades, E -0.230R, 90% CI [-0.272, -0.188], PF 0.61, total -358.5R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAGUSD@H4 | 1560 | -358.5 | 0.614 | 2 | ok |

_Run time 5 s._
