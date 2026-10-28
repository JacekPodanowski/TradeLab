# event_pre_holiday_pre_wide · REJECTED

The drift into the last US trading day before a market closure (closes 16:00 New York) (widened) (timing). Claim: with the detected side, 2.0 ATR within 23h.
Tracks: US500, NAS100, AUDUSD, BTCUSD, ETHUSD, EURJPY, EURUSD, GBPJPY, GBPUSD, GER40, JP225, NZDUSD, SOLUSD, UK100, USDCAD, USDCHF, USDJPY, XAGUSD, XAUUSD, XMRUSD, XNGUSD, XRPUSD, XTIUSD × H1. Tested 2026-10-28, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.09 < 0.1; as a trade -0.22R after costs on 1867

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1866 | 90 | +0.006 | [-0.075, +0.087] | 0.9062 |
| high | 575 | 82 | +0.042 | [-0.102, +0.185] | 0.6325 |
| low | 711 | 86 | +0.038 | [-0.102, +0.178] | 0.6497 |
| mid | 580 | 88 | -0.070 | [-0.183, +0.044] | 0.3101 |
| long | 1866 | 90 | +0.006 | [-0.075, +0.087] | 0.9062 |
| 1st half | 930 | 48 | -0.024 | [-0.130, +0.082] | 0.7075 |
| 2nd half | 936 | 42 | +0.035 | [-0.090, +0.160] | 0.6393 |
| AUDUSD@H1 | 90 | 90 | -0.077 | [-0.322, +0.168] | 0.6019 |
| BTCUSD@H1 | 80 | 80 | -0.253 | [-0.486, -0.019] | 0.0760 |
| ETHUSD@H1 | 79 | 79 | -0.138 | [-0.401, +0.125] | 0.3840 |
| EURJPY@H1 | 90 | 90 | -0.129 | [-0.369, +0.112] | 0.3758 |
| EURUSD@H1 | 90 | 90 | +0.084 | [-0.168, +0.336] | 0.5815 |
| GBPJPY@H1 | 90 | 90 | -0.093 | [-0.333, +0.147] | 0.5208 |
| GBPUSD@H1 | 90 | 90 | -0.055 | [-0.300, +0.190] | 0.7090 |
| GER40@H1 | 90 | 90 | +0.203 | [-0.042, +0.447] | 0.1714 |
| JP225@H1 | 90 | 90 | +0.026 | [-0.221, +0.272] | 0.8633 |
| NAS100@H1 | 90 | 90 | +0.288 | [+0.030, +0.547] | 0.0670 |
| NZDUSD@H1 | 90 | 90 | -0.282 | [-0.513, -0.052] | 0.0444 |
| SOLUSD@H1 | 40 | 40 | +0.446 | [+0.035, +0.857] | 0.0751 |
| UK100@H1 | 90 | 90 | +0.323 | [+0.065, +0.581] | 0.0403 |
| US500@H1 | 90 | 90 | +0.266 | [+0.010, +0.522] | 0.0880 |
| USDCAD@H1 | 90 | 90 | -0.205 | [-0.439, +0.028] | 0.1479 |
| USDCHF@H1 | 90 | 90 | -0.213 | [-0.445, +0.020] | 0.1325 |
| USDJPY@H1 | 90 | 90 | -0.222 | [-0.447, +0.003] | 0.1040 |
| XAGUSD@H1 | 90 | 90 | +0.043 | [-0.211, +0.296] | 0.7802 |
| XAUUSD@H1 | 90 | 90 | +0.269 | [+0.011, +0.526] | 0.0866 |
| XMRUSD@H1 | 14 | 14 | -0.115 | [-0.838, +0.608] | 0.7819 |
| XNGUSD@H1 | 76 | 76 | -0.024 | [-0.290, +0.241] | 0.8787 |
| XRPUSD@H1 | 57 | 57 | -0.060 | [-0.367, +0.248] | 0.7471 |
| XTIUSD@H1 | 80 | 80 | +0.133 | [-0.139, +0.405] | 0.4169 |

Target before stop: 32% of events vs 29% baseline (excess +0.036, 90% CI [+0.008, +0.064]).
FDR: p 0.9062, BH q 1.0000 over 621 tests (every formation ever tested, the untested at p = 1).
Detected on 1866 bars of 1392330; 1866 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1867 trades, E -0.219R, 90% CI [-0.292, -0.146], PF 0.70, total -408.6R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| US500@H1 | 90 | +2.1 | 1.039 | 0 | ok |
| NAS100@H1 | 90 | +13.2 | 1.25 | 0 | ok |
| AUDUSD@H1 | 90 | -17.0 | 0.751 | 0 | ok |
| BTCUSD@H1 | 80 | -39.9 | 0.407 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| ETHUSD@H1 | 79 | -30.6 | 0.526 | 0 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| EURJPY@H1 | 90 | -20.2 | 0.707 | 0 | ok |
| EURUSD@H1 | 90 | -1.3 | 0.979 | 0 | ok |
| GBPJPY@H1 | 90 | -18.0 | 0.728 | 0 | ok |
| GBPUSD@H1 | 90 | -12.9 | 0.805 | 0 | ok |
| GER40@H1 | 90 | +8.1 | 1.154 | 0 | ok |
| JP225@H1 | 89 | -21.2 | 0.679 | 1 | ok |
| NZDUSD@H1 | 90 | -43.1 | 0.472 | 0 | ok |
| SOLUSD@H1 | 40 | -10.0 | 0.641 | 0 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| UK100@H1 | 90 | +3.4 | 1.064 | 0 | ok |
| USDCAD@H1 | 90 | -31.3 | 0.566 | 0 | ok |
| USDCHF@H1 | 90 | -37.1 | 0.519 | 0 | ok |
| USDJPY@H1 | 90 | -31.4 | 0.56 | 0 | ok |
| XAGUSD@H1 | 90 | -35.4 | 0.494 | 0 | ok |
| XAUUSD@H1 | 90 | +11.5 | 1.203 | 0 | ok |
| XMRUSD@H1 | 15 | -9.0 | 0.268 | 0 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XNGUSD@H1 | 77 | -48.0 | 0.288 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 6 thin months (2017-07, 2018-07, 2019-03, 2019-04 ...) |
| XRPUSD@H1 | 57 | -36.5 | 0.263 | 0 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |
| XTIUSD@H1 | 80 | -4.0 | 0.924 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 125 s._
