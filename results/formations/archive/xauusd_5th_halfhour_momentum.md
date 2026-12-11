# xauusd_5th_halfhour_momentum · REJECTED

Gold 5th half-hour momentum into the US close (continuation). Claim: with the detected side, 1.0 ATR within 6 bars.
Tracks: XAUUSD × M5. Tested 2026-11-05, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.00 R, 90% CI top +0.03 < 0.1; as a trade -0.31R after costs on 2486

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2486 | 2486 | +0.003 | [-0.027, +0.033] | 0.8758 |
| high | 866 | 866 | +0.024 | [-0.026, +0.074] | 0.4305 |
| low | 884 | 884 | +0.010 | [-0.042, +0.061] | 0.7611 |
| mid | 736 | 736 | -0.030 | [-0.086, +0.026] | 0.3787 |
| long | 1281 | 1281 | -0.012 | [-0.054, +0.030] | 0.6444 |
| short | 1205 | 1205 | +0.019 | [-0.025, +0.062] | 0.4817 |
| 1st half | 1243 | 1243 | -0.001 | [-0.044, +0.042] | 0.9655 |
| 2nd half | 1243 | 1243 | +0.007 | [-0.036, +0.050] | 0.7909 |
| XAUUSD@M5 | 2486 | 2486 | +0.003 | [-0.027, +0.033] | 0.8758 |

Target before stop: 40% of events vs 40% baseline (excess +0.002, 90% CI [-0.014, +0.019]).
FDR: p 0.8758, BH q 1.0000 over 643 tests (every formation ever tested, the untested at p = 1).
Detected on 2486 bars of 785136; 2486 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 2486 trades, E -0.314R, 90% CI [-0.342, -0.285], PF 0.46, total -779.9R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M5 | 2486 | -779.9 | 0.462 | 0 | ok |

_Run time 17 s._
