# afs_plus_failed_sweep_continuation · REJECTED

AFs+ failed-sweep continuation (continuation). Claim: with the detected side, 1.0 ATR within 24 bars.
Tracks: NAS100, US500, XAUUSD, XTIUSD × H1. Tested 2026-11-12, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.01 R, 90% CI top +0.00 < 0.1; as a trade -0.16R after costs on 31965

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 14499 | 2581 | -0.009 | [-0.022, +0.005] | 0.2908 |
| high | 4909 | 1634 | -0.025 | [-0.048, -0.002] | 0.0725 |
| low | 5456 | 1779 | -0.010 | [-0.031, +0.011] | 0.4344 |
| mid | 4134 | 1793 | +0.013 | [-0.012, +0.038] | 0.3853 |
| long | 7304 | 2553 | +0.004 | [-0.016, +0.025] | 0.7268 |
| short | 7195 | 2547 | -0.022 | [-0.043, -0.000] | 0.0922 |
| 1st half | 7249 | 1338 | -0.021 | [-0.039, -0.002] | 0.0687 |
| 2nd half | 7250 | 1244 | +0.004 | [-0.015, +0.023] | 0.7554 |
| NAS100@H1 | 3766 | 2381 | -0.016 | [-0.041, +0.009] | 0.2860 |
| US500@H1 | 3716 | 2387 | -0.010 | [-0.035, +0.014] | 0.4901 |
| XAUUSD@H1 | 3816 | 2399 | -0.011 | [-0.036, +0.014] | 0.4597 |
| XTIUSD@H1 | 3201 | 2062 | +0.006 | [-0.023, +0.034] | 0.7507 |

Target before stop: 50% of events vs 50% baseline (excess -0.004, 90% CI [-0.011, +0.002]).
FDR: p 0.2908, BH q 0.6901 over 684 tests (every formation ever tested, the untested at p = 1).
Detected on 56710 bars of 248247; 14499 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 31965 trades, E -0.156R, 90% CI [-0.166, -0.146], PF 0.72, total -4976.5R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@H1 | 8133 | -966.7 | 0.779 | 17 | ok |
| US500@H1 | 8215 | -1887.1 | 0.606 | 35 | ok |
| XAUUSD@H1 | 8491 | -980.1 | 0.79 | 10 | ok |
| XTIUSD@H1 | 7126 | -1142.6 | 0.718 | 12 | 14 of 120 months without bars (2016-05 .. 2017-06); 1 thin months (2017-07) |

_Run time 28 s._
