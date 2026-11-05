# asia_session_expansion_reversal · REJECTED

Asia-session 5-min expansion bar reversal (reversal). Claim: with the detected side, 1.0 ATR within 6 bars.
Tracks: NAS100, BTCUSD, XAUUSD × M5. Tested 2026-11-05, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.02 < 0.1; as a trade -0.43R after costs on 44811

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 33619 | 2689 | +0.007 | [-0.002, +0.015] | 0.1877 |
| high | 11209 | 1976 | +0.015 | [+0.000, +0.030] | 0.0901 |
| low | 12691 | 2057 | -0.005 | [-0.019, +0.010] | 0.5930 |
| mid | 9719 | 2195 | +0.012 | [-0.003, +0.028] | 0.1966 |
| long | 16894 | 2655 | +0.002 | [-0.010, +0.015] | 0.7573 |
| short | 16725 | 2647 | +0.011 | [-0.001, +0.024] | 0.1256 |
| 1st half | 16809 | 1343 | +0.011 | [-0.002, +0.023] | 0.1538 |
| 2nd half | 16810 | 1347 | +0.003 | [-0.009, +0.015] | 0.6646 |
| BTCUSD@M5 | 9879 | 2304 | +0.012 | [-0.004, +0.028] | 0.2093 |
| NAS100@M5 | 9523 | 2506 | +0.002 | [-0.014, +0.018] | 0.8132 |
| XAUUSD@M5 | 14217 | 2554 | +0.006 | [-0.007, +0.020] | 0.4326 |

Target before stop: 46% of events vs 44% baseline (excess +0.027, 90% CI [+0.023, +0.032]).
FDR: p 0.1877, BH q 0.5761 over 645 tests (every formation ever tested, the untested at p = 1).
Detected on 49895 bars of 2281993; 33619 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 44811 trades, E -0.432R, 90% CI [-0.441, -0.424], PF 0.34, total -19377.2R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M5 | 10638 | -5534.8 | 0.204 | 2152 | ok |
| BTCUSD@M5 | 12357 | -5722.4 | 0.311 | 1833 | 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06) |
| XAUUSD@M5 | 21816 | -8120.0 | 0.428 | 4 | ok |

_Run time 53 s._
