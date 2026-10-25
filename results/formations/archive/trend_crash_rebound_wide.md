# trend_crash_rebound_wide · NEEDS_MORE_DATA

A fall with a volatility spike rebounds (trend followers' crash) (widened) (reversal). Claim: with the detected side, 1.0 ATR within 8d.
Tracks: NAS100, XAUUSD, XTIUSD, EURUSD, GBPUSD, USDJPY, AUDUSD, BTCUSD, ETHUSD, GER40, SOLUSD, US500, USDCAD, XAGUSD, XMRUSD, XRPUSD × H4. Tested 2026-10-07, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess -0.00 R, q 0.997; as a trade +0.05R after costs on 337

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 144 | 103 | -0.002 | [-0.152, +0.147] | 0.9789 |
| high | 141 | 101 | +0.020 | [-0.132, +0.172] | 0.8265 |
| mid | 3 | 3 | -1.062 | [-1.109, -1.015] | 0.0002 |
| long | 144 | 103 | -0.002 | [-0.152, +0.147] | 0.9789 |
| 1st half | 70 | 46 | +0.008 | [-0.224, +0.241] | 0.9515 |
| 2nd half | 74 | 57 | -0.013 | [-0.210, +0.185] | 0.9150 |
| AUDUSD@H4 | 8 | 8 | -0.042 | [-0.758, +0.674] | 0.9151 |
| EURUSD@H4 | 6 | 6 | +0.258 | [-0.554, +1.070] | 0.5509 |
| GBPUSD@H4 | 10 | 10 | -0.076 | [-0.660, +0.508] | 0.8159 |
| GER40@H4 | 24 | 24 | -0.150 | [-0.488, +0.189] | 0.4556 |
| NAS100@H4 | 28 | 28 | +0.118 | [-0.202, +0.438] | 0.5356 |
| US500@H4 | 34 | 34 | -0.084 | [-0.370, +0.202] | 0.6218 |
| USDCAD@H4 | 1 | 1 | -1.082 | - | - |
| USDJPY@H4 | 14 | 14 | -0.168 | [-0.640, +0.304] | 0.5398 |
| XAGUSD@H4 | 6 | 6 | +0.204 | [-0.646, +1.054] | 0.6490 |
| XAUUSD@H4 | 2 | 2 | +0.899 | [+0.899, +0.899] | 0.0000 |
| XTIUSD@H4 | 11 | 11 | +0.252 | [-0.271, +0.775] | 0.4034 |

Target before stop: 49% of events vs 46% baseline (excess +0.022, 90% CI [-0.053, +0.098]).
FDR: p 0.9789, BH q 0.9972 over 139 tests (every formation ever tested, the untested at p = 1).
Detected on 533 bars of 237837; 144 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 337 trades, E +0.054R, 90% CI [-0.093, +0.201], PF 1.12, total +18.2R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@H4 | 65 | +10.7 | 1.441 | 1 | ok |
| XAUUSD@H4 | 4 | +3.5 | - | 0 | ok |
| XTIUSD@H4 | 24 | -5.4 | 0.598 | 1 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| EURUSD@H4 | 15 | -2.5 | 0.697 | 0 | ok |
| GBPUSD@H4 | 19 | +0.9 | 1.112 | 0 | ok |
| USDJPY@H4 | 32 | -0.7 | 0.953 | 1 | ok |
| AUDUSD@H4 | 21 | +8.5 | 1.934 | 0 | ok |
| BTCUSD@H4 | 0 | +0.0 | - | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| ETHUSD@H4 | 0 | +0.0 | - | 0 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| GER40@H4 | 56 | +11.6 | 1.435 | 2 | ok |
| SOLUSD@H4 | 0 | +0.0 | - | 0 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| US500@H4 | 85 | -6.6 | 0.846 | 2 | ok |
| USDCAD@H4 | 3 | -2.4 | - | 0 | ok |
| XAGUSD@H4 | 13 | +0.4 | 1.077 | 0 | ok |
| XMRUSD@H4 | 0 | +0.0 | - | 0 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XRPUSD@H4 | 0 | +0.0 | - | 0 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |

_Run time 284 s._
