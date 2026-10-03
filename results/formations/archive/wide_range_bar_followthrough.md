# wide_range_bar_followthrough · REJECTED

Wide-range bar follow-through (continuation). Claim: with the detected side, 0.5 ATR within 1h.
Tracks: XAUUSD, NAS100, GBPUSD, BTCUSD × M15. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: edge +0.02 ATR (q 0.094) doesn't pay: -0.20R after costs

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only). Day-clustered errors.

| group | events | days | excess ATR | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 35671 | 2602 | +0.024 | [+0.007, +0.042] | 0.0220 |
| high | 14374 | 2374 | +0.015 | [-0.011, +0.041] | 0.3453 |
| low | 10464 | 2170 | +0.038 | [+0.002, +0.075] | 0.0866 |
| mid | 10833 | 2427 | +0.023 | [-0.010, +0.056] | 0.2469 |
| long | 17708 | 2600 | +0.015 | [-0.013, +0.044] | 0.3760 |
| short | 17963 | 2598 | +0.033 | [+0.005, +0.062] | 0.0567 |
| 1st half | 17835 | 1328 | +0.024 | [-0.000, +0.048] | 0.1070 |
| 2nd half | 17836 | 1274 | +0.025 | [-0.000, +0.050] | 0.1034 |
| BTCUSD@M15 | 7745 | 2242 | +0.083 | [+0.047, +0.119] | 0.0002 |
| GBPUSD@M15 | 9397 | 2578 | -0.028 | [-0.059, +0.003] | 0.1330 |
| NAS100@M15 | 9697 | 2572 | +0.056 | [+0.022, +0.090] | 0.0072 |
| XAUUSD@M15 | 8832 | 2548 | -0.006 | [-0.037, +0.026] | 0.7604 |

Reached 0.5 ATR: 75% of events vs 71% baseline (excess +0.043, 90% CI [+0.039, +0.047]).
FDR: p 0.0220, BH q 0.0936 over 81 tests (every formation ever tested, the untested at p = 1).
Detected on 44872 bars of 991859; 35671 events after the no-overlap rule.

## Mini-backtest

The claim as a trade (1-ATR stop, target 0.5 ATR, closed at the horizon), after costs: 44417 trades, E -0.198R, 90% CI [-0.204, -0.192], PF 0.51, total -8790.6R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M15 | 10738 | -1948.4 | 0.536 | 20 | ok |
| NAS100@M15 | 12971 | -1753.1 | 0.642 | 39 | ok |
| GBPUSD@M15 | 11756 | -2471.1 | 0.498 | 45 | ok |
| BTCUSD@M15 | 8952 | -2618.0 | 0.357 | 431 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |

_Run time 293 s._
