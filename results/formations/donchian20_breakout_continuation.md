# donchian20_breakout_continuation · REJECTED

20-bar Donchian breakout continuation (Turtle-style) (continuation). Claim: with the detected side, 1.5 ATR within 20 bars, in 40% of cases.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD × M30, H1. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.02 ATR, 90% CI top +0.06 < 0.1

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only). Day-clustered errors.

| group | events | days | excess ATR | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 45659 | 2604 | +0.020 | [-0.018, +0.059] | 0.3844 |
| high | 15511 | 2315 | +0.003 | [-0.053, +0.060] | 0.9287 |
| low | 16377 | 2302 | +0.046 | [-0.024, +0.116] | 0.2837 |
| mid | 13771 | 2477 | +0.009 | [-0.052, +0.071] | 0.8042 |
| long | 24068 | 2602 | +0.007 | [-0.053, +0.068] | 0.8414 |
| short | 21591 | 2593 | +0.035 | [-0.031, +0.100] | 0.3865 |
| 1st half | 22829 | 1364 | +0.025 | [-0.028, +0.078] | 0.4425 |
| 2nd half | 22830 | 1241 | +0.016 | [-0.039, +0.070] | 0.6411 |
| BTCUSD@H1 | 1862 | 1646 | +0.368 | [+0.213, +0.523] | 0.0001 |
| BTCUSD@M30 | 3706 | 2201 | +0.078 | [-0.034, +0.190] | 0.2496 |
| EURUSD@H1 | 2356 | 2074 | +0.018 | [-0.084, +0.120] | 0.7733 |
| EURUSD@M30 | 4679 | 2575 | -0.076 | [-0.160, +0.007] | 0.1322 |
| GBPUSD@H1 | 2405 | 2092 | -0.017 | [-0.121, +0.087] | 0.7898 |
| GBPUSD@M30 | 4649 | 2573 | -0.083 | [-0.170, +0.005] | 0.1193 |
| NAS100@H1 | 2304 | 2019 | +0.012 | [-0.105, +0.129] | 0.8674 |
| NAS100@M30 | 4575 | 2562 | +0.005 | [-0.095, +0.104] | 0.9383 |
| USDJPY@H1 | 2292 | 2020 | +0.102 | [-0.017, +0.222] | 0.1586 |
| USDJPY@M30 | 4541 | 2547 | +0.051 | [-0.035, +0.136] | 0.3294 |
| XAUUSD@H1 | 2166 | 1941 | +0.145 | [+0.030, +0.260] | 0.0385 |
| XAUUSD@M30 | 4349 | 2537 | +0.019 | [-0.067, +0.106] | 0.7157 |
| XTIUSD@H1 | 1962 | 1739 | -0.051 | [-0.172, +0.071] | 0.4944 |
| XTIUSD@M30 | 3813 | 2220 | -0.032 | [-0.133, +0.068] | 0.5983 |

Reached 1.5 ATR: 62% of events vs 61% baseline (excess +0.003, 90% CI [-0.001, +0.008]); claimed 40%.
FDR: p 0.3844, BH q 0.7550 over 55 tests (every formation ever tested, the untested at p = 1).
Detected on 90824 bars of 1281152; 45659 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 77 s._
