# xauusd_m1_sweep_reclaim · REJECTED

XAUUSD M1 sweep-and-reclaim scalp (reversal). Claim: with the detected side, 0.8 ATR within 15 bars.
Tracks: XAUUSD × M1, M5, M15. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.00 R, 90% CI top +0.01 < 0.1; as a trade -0.34R after costs on 13909

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.8 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 8112 | 1510 | -0.004 | [-0.023, +0.015] | 0.7122 |
| high | 3504 | 1021 | -0.004 | [-0.032, +0.024] | 0.8203 |
| low | 2130 | 697 | +0.048 | [+0.011, +0.084] | 0.0310 |
| mid | 2478 | 957 | -0.050 | [-0.082, -0.017] | 0.0122 |
| long | 3854 | 752 | +0.006 | [-0.023, +0.034] | 0.7462 |
| short | 4258 | 837 | -0.013 | [-0.039, +0.013] | 0.4000 |
| 1st half | 4056 | 770 | +0.021 | [-0.005, +0.048] | 0.1890 |
| 2nd half | 4056 | 741 | -0.030 | [-0.057, -0.002] | 0.0738 |
| XAUUSD@M1 | 4133 | 1477 | -0.019 | [-0.042, +0.004] | 0.1743 |
| XAUUSD@M15 | 1726 | 1370 | +0.032 | [-0.003, +0.067] | 0.1366 |
| XAUUSD@M5 | 2253 | 1426 | -0.005 | [-0.037, +0.026] | 0.7758 |

Target before stop: 55% of events vs 55% baseline (excess -0.002, 90% CI [-0.012, +0.009]).
FDR: p 0.7122, BH q - over 160 tests (every formation ever tested, the untested at p = 1).
Detected on 17265 bars of 4952004; 8112 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 0.8 ATR, closed at the horizon), after costs: 13909 trades, E -0.340R, 90% CI [-0.356, -0.323], PF 0.42, total -4723.7R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M1 | 7099 | -3245.8 | 0.289 | 13 | ok |
| XAUUSD@M5 | 3954 | -969.3 | 0.543 | 4 | ok |
| XAUUSD@M15 | 2856 | -508.5 | 0.649 | 2 | ok |

_Run time 126 s._
