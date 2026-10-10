# one_way_open · REJECTED

One-way open (continuation). Claim: with the detected side, 1.0 ATR within 10 bars.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD × M30. Tested 2026-10-10, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.02 < 0.1; as a trade -0.17R after costs on 11662

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 11863 | 2583 | +0.009 | [-0.006, +0.024] | 0.3124 |
| high | 4178 | 1770 | +0.012 | [-0.013, +0.037] | 0.4382 |
| low | 4124 | 1767 | +0.014 | [-0.011, +0.039] | 0.3485 |
| mid | 3561 | 1835 | +0.000 | [-0.027, +0.027] | 0.9836 |
| long | 6067 | 2359 | +0.002 | [-0.020, +0.025] | 0.8601 |
| short | 5796 | 2347 | +0.016 | [-0.006, +0.039] | 0.2302 |
| 1st half | 5931 | 1334 | +0.013 | [-0.007, +0.034] | 0.2867 |
| 2nd half | 5932 | 1250 | +0.005 | [-0.017, +0.027] | 0.7011 |
| BTCUSD@M30 | 1669 | 1433 | -0.021 | [-0.058, +0.015] | 0.3374 |
| EURUSD@M30 | 1518 | 1366 | -0.022 | [-0.063, +0.019] | 0.3824 |
| GBPUSD@M30 | 1495 | 1344 | +0.019 | [-0.023, +0.061] | 0.4615 |
| NAS100@M30 | 2169 | 1835 | +0.004 | [-0.028, +0.036] | 0.8230 |
| USDJPY@M30 | 1723 | 1537 | +0.038 | [+0.000, +0.076] | 0.0980 |
| XAUUSD@M30 | 1851 | 1619 | +0.019 | [-0.017, +0.055] | 0.3836 |
| XTIUSD@M30 | 1438 | 1275 | +0.027 | [-0.015, +0.069] | 0.2846 |

Target before stop: 50% of events vs 49% baseline (excess +0.004, 90% CI [-0.003, +0.012]).
FDR: p 0.3124, BH q 0.6898 over 221 tests (every formation ever tested, the untested at p = 1).
Detected on 13223 bars of 896886; 11863 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 11662 trades, E -0.172R, 90% CI [-0.188, -0.156], PF 0.70, total -2007.7R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M30 | 1776 | -204.5 | 0.787 | 1 | ok |
| NAS100@M30 | 2056 | -365.4 | 0.675 | 0 | ok |
| EURUSD@M30 | 1561 | -259.8 | 0.714 | 1 | ok |
| GBPUSD@M30 | 1560 | -169.2 | 0.801 | 3 | ok |
| USDJPY@M30 | 1682 | -226.8 | 0.757 | 0 | ok |
| BTCUSD@M30 | 1532 | -461.5 | 0.51 | 53 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| XTIUSD@M30 | 1495 | -320.6 | 0.631 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 48 s._
