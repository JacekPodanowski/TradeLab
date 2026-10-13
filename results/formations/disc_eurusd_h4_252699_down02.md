# disc_eurusd_h4_252699_down02 · REJECTED

A tight range (1.4 ATR high to low) over 12 bars, before a 2-ATR move down within 6 bars (EURUSD H4) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: EURUSD × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.00 R, 90% CI top +0.06 < 0.1; as a trade -0.05R after costs on 1989

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1203 | 1203 | +0.005 | [-0.053, +0.062] | 0.8958 |
| high | 323 | 323 | -0.045 | [-0.149, +0.059] | 0.4776 |
| low | 523 | 523 | +0.031 | [-0.060, +0.122] | 0.5774 |
| mid | 357 | 357 | +0.011 | [-0.094, +0.116] | 0.8659 |
| short | 1203 | 1203 | +0.005 | [-0.053, +0.062] | 0.8958 |
| 1st half | 601 | 601 | +0.045 | [-0.037, +0.127] | 0.3688 |
| 2nd half | 602 | 602 | -0.036 | [-0.116, +0.045] | 0.4649 |
| EURUSD@H4 | 1203 | 1203 | +0.005 | [-0.053, +0.062] | 0.8958 |

Target before stop: 19% of events vs 20% baseline (excess -0.001, 90% CI [-0.020, +0.017]).
FDR: p 0.8958, BH q 1.0000 over 365 tests (every formation ever tested, the untested at p = 1).
Detected on 5825 bars of 17259; 1203 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1989 trades, E -0.048R, 90% CI [-0.091, -0.004], PF 0.92, total -95.4R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| EURUSD@H4 | 1989 | -95.4 | 0.916 | 3 | ok |

_Run time 6 s._
