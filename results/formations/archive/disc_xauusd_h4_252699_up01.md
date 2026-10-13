# disc_xauusd_h4_252699_up01 · REJECTED

A tight range (1.3 ATR high to low) over 12 bars, before a 2-ATR move up within 6 bars (XAUUSD H4) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XAUUSD × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.06 R, 90% CI top +0.00 < 0.1; as a trade -0.07R after costs on 1905

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1078 | 1078 | -0.057 | [-0.116, +0.002] | 0.1145 |
| high | 342 | 342 | -0.064 | [-0.165, +0.037] | 0.2988 |
| low | 462 | 462 | -0.107 | [-0.199, -0.014] | 0.0572 |
| mid | 274 | 274 | +0.035 | [-0.086, +0.157] | 0.6299 |
| long | 1078 | 1078 | -0.057 | [-0.116, +0.002] | 0.1145 |
| 1st half | 539 | 539 | -0.076 | [-0.159, +0.008] | 0.1357 |
| 2nd half | 539 | 539 | -0.038 | [-0.123, +0.047] | 0.4579 |
| XAUUSD@H4 | 1078 | 1078 | -0.057 | [-0.116, +0.002] | 0.1145 |

Target before stop: 17% of events vs 20% baseline (excess -0.031, 90% CI [-0.050, -0.012]).
FDR: p 0.1145, BH q 0.4666 over 361 tests (every formation ever tested, the untested at p = 1).
Detected on 5035 bars of 17140; 1078 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1905 trades, E -0.069R, 90% CI [-0.114, -0.024], PF 0.88, total -132.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H4 | 1905 | -132.3 | 0.876 | 2 | ok |

_Run time 6 s._
