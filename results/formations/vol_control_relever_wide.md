# vol_control_relever_wide · NEEDS_MORE_DATA

Index volatility falls back after a spike in a rising year (the vol-control funds re-lever) (widened) (continuation). Claim: with the detected side, 1.0 ATR within 8d.
Tracks: NAS100, US500, GER40, UK100, JP225, AUDUSD, BTCUSD, ETHUSD, EURJPY, EURUSD, GBPJPY, GBPUSD, NZDUSD, SOLUSD, USDCAD, USDCHF, USDJPY, XAGUSD, XAUUSD, XMRUSD, XNGUSD, XRPUSD, XTIUSD × H4. Tested 2026-10-17, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.08 R, q 0.767; as a trade +0.08R after costs on 147

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 151 | 125 | +0.076 | [-0.060, +0.212] | 0.3548 |
| high | 142 | 117 | +0.057 | [-0.083, +0.197] | 0.5003 |
| mid | 9 | 8 | +0.376 | [-0.268, +1.020] | 0.3047 |
| long | 151 | 125 | +0.076 | [-0.060, +0.212] | 0.3548 |
| 1st half | 75 | 63 | -0.020 | [-0.216, +0.175] | 0.8638 |
| 2nd half | 76 | 62 | +0.171 | [-0.015, +0.357] | 0.1302 |
| AUDUSD@H4 | 2 | 2 | +0.959 | [+0.946, +0.972] | 0.0013 |
| EURJPY@H4 | 10 | 10 | -0.092 | [-0.704, +0.519] | 0.7886 |
| EURUSD@H4 | 3 | 3 | -0.594 | [-1.217, +0.030] | 0.1086 |
| GBPJPY@H4 | 12 | 12 | +0.253 | [-0.202, +0.707] | 0.3394 |
| GBPUSD@H4 | 3 | 3 | -0.341 | [-2.288, +1.605] | 0.6595 |
| GER40@H4 | 6 | 6 | +0.106 | [-0.698, +0.910] | 0.8010 |
| JP225@H4 | 9 | 9 | +0.158 | [-0.448, +0.765] | 0.6403 |
| NAS100@H4 | 16 | 16 | -0.101 | [-0.523, +0.321] | 0.6813 |
| UK100@H4 | 9 | 9 | -0.039 | [-0.596, +0.519] | 0.9006 |
| US500@H4 | 15 | 15 | +0.195 | [-0.237, +0.627] | 0.4403 |
| USDCAD@H4 | 4 | 4 | +0.199 | [-0.917, +1.315] | 0.7026 |
| USDCHF@H4 | 6 | 6 | +0.131 | [-0.680, +0.942] | 0.7578 |
| USDJPY@H4 | 12 | 12 | -0.444 | [-0.935, +0.047] | 0.1326 |
| XAGUSD@H4 | 16 | 16 | +0.113 | [-0.296, +0.522] | 0.6348 |
| XAUUSD@H4 | 14 | 14 | +0.476 | [+0.119, +0.832] | 0.0343 |
| XNGUSD@H4 | 10 | 10 | +0.157 | [-0.496, +0.810] | 0.6699 |
| XTIUSD@H4 | 4 | 4 | +0.238 | [-0.920, +1.396] | 0.6620 |

Target before stop: 50% of events vs 48% baseline (excess +0.027, 90% CI [-0.045, +0.098]).
FDR: p 0.3548, BH q 0.7672 over 586 tests (every formation ever tested, the untested at p = 1).
Detected on 171 bars of 392918; 151 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 147 trades, E +0.080R, 90% CI [-0.066, +0.226], PF 1.20, total +11.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@H4 | 16 | -2.3 | 0.708 | 0 | ok |
| US500@H4 | 14 | -0.5 | 0.922 | 0 | ok |
| GER40@H4 | 5 | +0.7 | 1.325 | 0 | ok |
| UK100@H4 | 7 | -0.3 | 0.909 | 0 | ok |
| JP225@H4 | 9 | +3.3 | 2.57 | 0 | ok |
| AUDUSD@H4 | 2 | +1.5 | - | 0 | ok |
| BTCUSD@H4 | 0 | +0.0 | - | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| ETHUSD@H4 | 0 | +0.0 | - | 0 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| EURJPY@H4 | 10 | +0.3 | 1.065 | 0 | ok |
| EURUSD@H4 | 2 | -1.4 | - | 0 | ok |
| GBPJPY@H4 | 11 | +6.0 | 3.954 | 0 | ok |
| GBPUSD@H4 | 4 | -1.4 | 0.479 | 0 | ok |
| NZDUSD@H4 | 1 | +0.4 | - | 0 | ok |
| SOLUSD@H4 | 0 | +0.0 | - | 0 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| USDCAD@H4 | 5 | +2.1 | 3.076 | 0 | ok |
| USDCHF@H4 | 5 | +0.8 | 1.378 | 0 | ok |
| USDJPY@H4 | 15 | -3.3 | 0.639 | 0 | ok |
| XAGUSD@H4 | 13 | -0.1 | 0.985 | 0 | ok |
| XAUUSD@H4 | 14 | +6.7 | 3.862 | 0 | ok |
| XMRUSD@H4 | 0 | +0.0 | - | 0 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XNGUSD@H4 | 10 | -2.5 | 0.551 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 6 thin months (2017-07, 2018-07, 2019-03, 2019-04 ...) |
| XRPUSD@H4 | 0 | +0.0 | - | 0 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |
| XTIUSD@H4 | 4 | +1.7 | 2.675 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 245 s._
