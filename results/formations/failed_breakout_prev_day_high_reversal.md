# failed_breakout_prev_day_high_reversal · REJECTED

Failed breakout above previous-day high reversal (reversal). Claim: with the detected side, 1.0 ATR within 8 bars.
Tracks: NAS100, US500, GER40, UK100, JP225 × M15, H1. Tested 2026-11-01, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.00 R, 90% CI top +0.01 < 0.1; as a trade -0.29R after costs on 79927

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 38876 | 2141 | -0.003 | [-0.014, +0.009] | 0.7067 |
| high | 10069 | 1336 | -0.025 | [-0.047, -0.004] | 0.0549 |
| low | 16494 | 1594 | +0.005 | [-0.012, +0.022] | 0.6123 |
| mid | 12313 | 1722 | +0.005 | [-0.013, +0.024] | 0.6404 |
| short | 38876 | 2141 | -0.003 | [-0.014, +0.009] | 0.7067 |
| 1st half | 19438 | 1041 | -0.011 | [-0.028, +0.006] | 0.2880 |
| 2nd half | 19438 | 1101 | +0.006 | [-0.011, +0.022] | 0.5822 |
| GER40@H1 | 1967 | 1307 | -0.047 | [-0.082, -0.011] | 0.0305 |
| GER40@M15 | 5763 | 1372 | +0.005 | [-0.016, +0.026] | 0.6979 |
| JP225@H1 | 2045 | 1236 | +0.015 | [-0.021, +0.051] | 0.4970 |
| JP225@M15 | 6188 | 1353 | +0.005 | [-0.017, +0.027] | 0.6907 |
| NAS100@H1 | 2068 | 1378 | +0.023 | [-0.010, +0.057] | 0.2550 |
| NAS100@M15 | 6056 | 1508 | -0.019 | [-0.039, +0.001] | 0.1239 |
| UK100@H1 | 1867 | 1289 | -0.015 | [-0.053, +0.023] | 0.5122 |
| UK100@M15 | 5324 | 1347 | +0.009 | [-0.014, +0.031] | 0.5208 |
| US500@H1 | 1986 | 1331 | -0.002 | [-0.037, +0.033] | 0.9335 |
| US500@M15 | 5612 | 1462 | -0.009 | [-0.030, +0.011] | 0.4546 |

Target before stop: 43% of events vs 44% baseline (excess -0.006, 90% CI [-0.012, -0.000]).
FDR: p 0.7067, BH q 0.9773 over 630 tests (every formation ever tested, the untested at p = 1).
Detected on 139073 bars of 1610814; 38876 events after the no-overlap rule; 12 left out (too few baseline bars in their stratum).

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 79927 trades, E -0.292R, 90% CI [-0.303, -0.281], PF 0.53, total -23305.4R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M15 | 13093 | -3498.9 | 0.563 | 909 | ok |
| NAS100@H1 | 4100 | -567.2 | 0.739 | 10 | ok |
| US500@M15 | 11721 | -5263.0 | 0.371 | 1579 | ok |
| US500@H1 | 3899 | -883.8 | 0.609 | 26 | ok |
| GER40@M15 | 11963 | -2225.7 | 0.667 | 85 | ok |
| GER40@H1 | 3788 | -490.3 | 0.757 | 3 | ok |
| UK100@M15 | 11279 | -3473.4 | 0.511 | 138 | ok |
| UK100@H1 | 3546 | -574.3 | 0.706 | 24 | ok |
| JP225@M15 | 12751 | -5411.0 | 0.387 | 132 | ok |
| JP225@H1 | 3787 | -917.8 | 0.597 | 15 | ok |

_Run time 98 s._
