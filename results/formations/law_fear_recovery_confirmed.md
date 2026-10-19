# law_fear_recovery_confirmed · NEEDS_MORE_DATA

Buy when the fear index confirms a recovery from extreme fear, not at the first extreme close (timing). Claim: with the detected side, 2.0 ATR within 28d.
Tracks: US500, NAS100, GER40, JP225, UK100, XAUUSD, BTCUSD, ETHUSD, EURUSD, GBPUSD, USDJPY × H4. Tested 2026-10-19, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess -0.22 R, q 0.686; as a trade -0.07R after costs on 174

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 108 | 12 | -0.221 | [-0.564, +0.123] | 0.2730 |
| high | 68 | 11 | -0.364 | [-0.849, +0.122] | 0.2044 |
| low | 25 | 9 | -0.017 | [-0.428, +0.394] | 0.9396 |
| mid | 15 | 8 | +0.089 | [-0.737, +0.915] | 0.8443 |
| long | 108 | 12 | -0.221 | [-0.564, +0.123] | 0.2730 |
| 1st half | 54 | 6 | -0.040 | [-0.602, +0.522] | 0.8907 |
| 2nd half | 54 | 6 | -0.401 | [-0.934, +0.132] | 0.1901 |
| EURUSD@H4 | 12 | 12 | -0.256 | [-0.953, +0.440] | 0.5223 |
| GBPUSD@H4 | 12 | 12 | -0.244 | [-0.942, +0.455] | 0.5440 |
| GER40@H4 | 12 | 12 | -0.595 | [-1.192, +0.002] | 0.1012 |
| JP225@H4 | 12 | 12 | -0.137 | [-0.896, +0.622] | 0.7523 |
| NAS100@H4 | 12 | 12 | -0.673 | [-1.282, -0.064] | 0.0728 |
| UK100@H4 | 12 | 12 | -0.509 | [-1.165, +0.147] | 0.1907 |
| US500@H4 | 12 | 12 | -0.647 | [-1.244, -0.049] | 0.0780 |
| USDJPY@H4 | 12 | 12 | +1.144 | [+0.468, +1.819] | 0.0113 |
| XAUUSD@H4 | 12 | 12 | -0.068 | [-0.839, +0.703] | 0.8771 |

Target before stop: 29% of events vs 35% baseline (excess -0.067, 90% CI [-0.182, +0.047]).
FDR: p 0.2730, BH q 0.6855 over 592 tests (every formation ever tested, the untested at p = 1).
Detected on 335 bars of 184104; 108 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 174 trades, E -0.075R, 90% CI [-0.292, +0.143], PF 0.89, total -13.0R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| US500@H4 | 19 | -6.0 | 0.6 | 0 | ok |
| NAS100@H4 | 17 | -6.4 | 0.544 | 0 | ok |
| GER40@H4 | 20 | -3.8 | 0.744 | 0 | ok |
| JP225@H4 | 19 | -3.8 | 0.725 | 0 | ok |
| UK100@H4 | 19 | -8.5 | 0.449 | 0 | ok |
| XAUUSD@H4 | 17 | +3.2 | 1.326 | 0 | ok |
| BTCUSD@H4 | 0 | +0.0 | - | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| ETHUSD@H4 | 0 | +0.0 | - | 0 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| EURUSD@H4 | 20 | -3.0 | 0.797 | 0 | ok |
| GBPUSD@H4 | 21 | -3.1 | 0.795 | 0 | ok |
| USDJPY@H4 | 22 | +18.4 | 3.012 | 0 | ok |

_Run time 37 s._
