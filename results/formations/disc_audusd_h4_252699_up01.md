# disc_audusd_h4_252699_up01 · REJECTED

A steady fall of 1.5 ATR over 12 bars, before a 2-ATR move up within 6 bars (AUDUSD H4) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: AUDUSD × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.03 R, 90% CI top +0.10 < 0.1; as a trade -0.05R after costs on 1757

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 973 | 973 | +0.031 | [-0.034, +0.096] | 0.4361 |
| high | 288 | 288 | -0.013 | [-0.131, +0.105] | 0.8584 |
| low | 396 | 396 | +0.049 | [-0.057, +0.154] | 0.4448 |
| mid | 289 | 289 | +0.049 | [-0.066, +0.165] | 0.4828 |
| long | 973 | 973 | +0.031 | [-0.034, +0.096] | 0.4361 |
| 1st half | 486 | 486 | +0.061 | [-0.030, +0.151] | 0.2687 |
| 2nd half | 487 | 487 | +0.001 | [-0.093, +0.094] | 0.9894 |
| AUDUSD@H4 | 973 | 973 | +0.031 | [-0.034, +0.096] | 0.4361 |

Target before stop: 20% of events vs 19% baseline (excess +0.009, 90% CI [-0.013, +0.030]).
FDR: p 0.4361, BH q 0.8626 over 452 tests (every formation ever tested, the untested at p = 1).
Detected on 4044 bars of 17259; 973 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1757 trades, E -0.046R, 90% CI [-0.096, +0.004], PF 0.92, total -80.9R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| AUDUSD@H4 | 1757 | -80.9 | 0.92 | 4 | ok |

_Run time 5 s._
