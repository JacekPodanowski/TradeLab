# camarilla_h4_l4_breakout · REJECTED

A close beyond yesterday's Camarilla H4 / L4 level runs on (breakout). Claim: with the detected side, 1.0 ATR within 4h.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, XTIUSD, BTCUSD × M15. Tested 2026-10-06, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.01 R, 90% CI top +0.01 < 0.1; as a trade -0.22R after costs on 14379

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 10919 | 2510 | -0.005 | [-0.021, +0.011] | 0.6011 |
| high | 4484 | 1815 | +0.001 | [-0.023, +0.026] | 0.9339 |
| low | 3153 | 1498 | -0.007 | [-0.035, +0.022] | 0.6918 |
| mid | 3282 | 1719 | -0.012 | [-0.041, +0.017] | 0.4993 |
| long | 5614 | 2132 | -0.021 | [-0.043, +0.001] | 0.1198 |
| short | 5305 | 2056 | +0.012 | [-0.011, +0.034] | 0.4023 |
| 1st half | 5458 | 1311 | -0.005 | [-0.027, +0.016] | 0.6911 |
| 2nd half | 5461 | 1200 | -0.005 | [-0.029, +0.019] | 0.7307 |
| BTCUSD@M15 | 1595 | 1065 | +0.037 | [-0.003, +0.078] | 0.1323 |
| EURUSD@M15 | 1663 | 1270 | +0.020 | [-0.019, +0.059] | 0.4070 |
| GBPUSD@M15 | 1625 | 1260 | -0.020 | [-0.060, +0.019] | 0.3917 |
| NAS100@M15 | 1462 | 1167 | +0.036 | [-0.006, +0.079] | 0.1618 |
| USDJPY@M15 | 1679 | 1225 | -0.038 | [-0.078, +0.002] | 0.1216 |
| XAUUSD@M15 | 1592 | 1205 | -0.039 | [-0.080, +0.001] | 0.1059 |
| XTIUSD@M15 | 1303 | 1031 | -0.032 | [-0.076, +0.012] | 0.2340 |

Target before stop: 47% of events vs 47% baseline (excess +0.003, 90% CI [-0.005, +0.011]).
FDR: p 0.6011, BH q 0.8294 over 116 tests (every formation ever tested, the untested at p = 1).
Detected on 16592 bars of 1777407; 10919 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 14379 trades, E -0.222R, 90% CI [-0.236, -0.208], PF 0.62, total -3192.5R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M15 | 2125 | -468.0 | 0.617 | 3 | ok |
| NAS100@M15 | 1920 | -266.8 | 0.741 | 4 | ok |
| EURUSD@M15 | 2157 | -354.9 | 0.708 | 7 | ok |
| GBPUSD@M15 | 2123 | -385.2 | 0.682 | 3 | ok |
| USDJPY@M15 | 2234 | -537.0 | 0.603 | 4 | ok |
| XTIUSD@M15 | 1721 | -528.6 | 0.488 | 2 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| BTCUSD@M15 | 2099 | -651.9 | 0.496 | 124 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |

_Run time 99 s._
