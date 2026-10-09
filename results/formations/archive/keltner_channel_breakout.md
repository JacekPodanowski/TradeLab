# keltner_channel_breakout · REJECTED

Close beyond the Keltner channel continues (breakout). Claim: with the detected side, 1.0 ATR within 20 bars.
Tracks: EURUSD, GBPUSD, USDJPY, XAUUSD, NAS100 × H1, H4. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: edge +0.04 R (q 0.009) doesn't pay: -0.06R after costs

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 9700 | 2501 | +0.038 | [+0.020, +0.056] | 0.0006 |
| high | 3632 | 1606 | +0.019 | [-0.010, +0.049] | 0.2758 |
| low | 3071 | 1453 | +0.066 | [+0.035, +0.096] | 0.0004 |
| mid | 2997 | 1657 | +0.032 | [+0.000, +0.063] | 0.0966 |
| long | 5021 | 2129 | +0.053 | [+0.028, +0.078] | 0.0004 |
| short | 4679 | 2025 | +0.021 | [-0.004, +0.047] | 0.1668 |
| 1st half | 4850 | 1275 | +0.057 | [+0.031, +0.082] | 0.0003 |
| 2nd half | 4850 | 1227 | +0.019 | [-0.007, +0.044] | 0.2241 |
| EURUSD@H1 | 1603 | 1526 | -0.003 | [-0.045, +0.038] | 0.8958 |
| EURUSD@H4 | 359 | 358 | -0.018 | [-0.105, +0.070] | 0.7395 |
| GBPUSD@H1 | 1627 | 1540 | -0.009 | [-0.050, +0.032] | 0.7173 |
| GBPUSD@H4 | 347 | 346 | +0.035 | [-0.053, +0.124] | 0.5117 |
| NAS100@H1 | 1647 | 1546 | +0.109 | [+0.069, +0.150] | 0.0000 |
| NAS100@H4 | 399 | 398 | +0.047 | [-0.036, +0.130] | 0.3483 |
| USDJPY@H1 | 1537 | 1441 | +0.046 | [+0.004, +0.088] | 0.0716 |
| USDJPY@H4 | 352 | 349 | +0.039 | [-0.048, +0.126] | 0.4617 |
| XAUUSD@H1 | 1481 | 1418 | +0.059 | [+0.016, +0.102] | 0.0236 |
| XAUUSD@H4 | 348 | 348 | +0.029 | [-0.059, +0.118] | 0.5889 |

Target before stop: 52% of events vs 50% baseline (excess +0.019, 90% CI [+0.010, +0.028]).
FDR: p 0.0006, BH q 0.0085 over 204 tests (every formation ever tested, the untested at p = 1).
Detected on 16808 bars of 424041; 9700 events after the no-overlap rule.

## Mini-backtest

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 15991 trades, E -0.061R, 90% CI [-0.076, -0.045], PF 0.88, total -969.7R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| EURUSD@H1 | 2526 | -281.9 | 0.799 | 2 | ok |
| EURUSD@H4 | 700 | -37.7 | 0.898 | 3 | ok |
| GBPUSD@H1 | 2510 | -211.3 | 0.844 | 3 | ok |
| GBPUSD@H4 | 648 | -34.9 | 0.897 | 0 | ok |
| USDJPY@H1 | 2522 | -203.0 | 0.85 | 3 | ok |
| USDJPY@H4 | 693 | +3.3 | 1.01 | 0 | ok |
| XAUUSD@H1 | 2379 | -139.6 | 0.887 | 1 | ok |
| XAUUSD@H4 | 667 | -8.1 | 0.976 | 0 | ok |
| NAS100@H1 | 2590 | -54.7 | 0.956 | 9 | ok |
| NAS100@H4 | 756 | -1.7 | 0.995 | 4 | ok |

_Run time 122 s._
