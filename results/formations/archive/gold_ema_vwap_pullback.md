# gold_ema_vwap_pullback · REJECTED

Gold pullback to the 50-EMA on the right side of VWAP (continuation). Claim: with the detected side, 1.0 ATR within 5 bars.
Tracks: XAUUSD × M15. Tested 2026-10-10, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.03 < 0.1; as a trade -0.17R after costs on 6348

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 5367 | 2093 | +0.008 | [-0.013, +0.028] | 0.5399 |
| high | 1567 | 883 | +0.018 | [-0.020, +0.056] | 0.4371 |
| low | 2125 | 1060 | +0.015 | [-0.018, +0.048] | 0.4557 |
| mid | 1675 | 1017 | -0.011 | [-0.048, +0.026] | 0.6195 |
| long | 2868 | 1395 | -0.007 | [-0.036, +0.021] | 0.6682 |
| short | 2499 | 1220 | +0.025 | [-0.005, +0.055] | 0.1730 |
| 1st half | 2683 | 1046 | +0.002 | [-0.027, +0.031] | 0.9055 |
| 2nd half | 2684 | 1048 | +0.013 | [-0.016, +0.043] | 0.4594 |
| XAUUSD@M15 | 5367 | 2093 | +0.008 | [-0.013, +0.028] | 0.5399 |

Target before stop: 41% of events vs 40% baseline (excess +0.010, 90% CI [-0.001, +0.021]).
FDR: p 0.5399, BH q 0.8583 over 216 tests (every formation ever tested, the untested at p = 1).
Detected on 8197 bars of 261868; 5367 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 6348 trades, E -0.169R, 90% CI [-0.188, -0.150], PF 0.67, total -1071.6R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M15 | 6348 | -1071.6 | 0.674 | 15 | ok |

_Run time 14 s._
