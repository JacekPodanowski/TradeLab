# d1_level_break_h4_wide · REJECTED

An H4 close beyond a daily level touched three times, in the daily trend, runs (widened) (breakout). Claim: with the detected side, 2.0 ATR within 5d.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD, AUDUSD, ETHUSD, GER40, SOLUSD, US500, USDCAD, XAGUSD, XMRUSD, XRPUSD × H4. Tested 2026-10-07, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: doesn't pay: excess +0.04 R (q 0.556), but as a trade -0.11R after costs, 90% CI top -0.07 < 0 on 2997

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1680 | 1162 | +0.043 | [-0.018, +0.104] | 0.2427 |
| high | 558 | 452 | -0.016 | [-0.120, +0.088] | 0.7979 |
| low | 664 | 530 | +0.080 | [-0.016, +0.176] | 0.1708 |
| mid | 458 | 408 | +0.062 | [-0.049, +0.172] | 0.3577 |
| long | 853 | 693 | -0.003 | [-0.085, +0.079] | 0.9562 |
| short | 827 | 661 | +0.090 | [+0.003, +0.177] | 0.0873 |
| 1st half | 840 | 625 | +0.138 | [+0.054, +0.222] | 0.0071 |
| 2nd half | 840 | 537 | -0.052 | [-0.138, +0.034] | 0.3210 |
| AUDUSD@H4 | 140 | 140 | +0.150 | [-0.053, +0.353] | 0.2246 |
| BTCUSD@H4 | 72 | 72 | +0.197 | [-0.097, +0.490] | 0.2681 |
| ETHUSD@H4 | 87 | 87 | -0.023 | [-0.276, +0.231] | 0.8813 |
| EURUSD@H4 | 138 | 138 | +0.045 | [-0.156, +0.247] | 0.7089 |
| GBPUSD@H4 | 154 | 154 | +0.066 | [-0.123, +0.254] | 0.5645 |
| GER40@H4 | 107 | 107 | +0.187 | [-0.049, +0.423] | 0.1908 |
| NAS100@H4 | 68 | 68 | +0.146 | [-0.150, +0.442] | 0.4142 |
| SOLUSD@H4 | 54 | 54 | -0.252 | [-0.549, +0.045] | 0.1607 |
| US500@H4 | 92 | 92 | +0.074 | [-0.171, +0.319] | 0.6166 |
| USDCAD@H4 | 173 | 173 | -0.072 | [-0.243, +0.099] | 0.4867 |
| USDJPY@H4 | 132 | 132 | +0.157 | [-0.055, +0.369] | 0.2228 |
| XAGUSD@H4 | 116 | 116 | +0.019 | [-0.200, +0.237] | 0.8865 |
| XAUUSD@H4 | 99 | 99 | +0.004 | [-0.228, +0.237] | 0.9751 |
| XMRUSD@H4 | 14 | 14 | +0.065 | [-0.651, +0.780] | 0.8755 |
| XRPUSD@H4 | 149 | 149 | -0.090 | [-0.258, +0.079] | 0.3813 |
| XTIUSD@H4 | 85 | 85 | +0.014 | [-0.244, +0.272] | 0.9281 |

Target before stop: 33% of events vs 32% baseline (excess +0.010, 90% CI [-0.010, +0.030]).
FDR: p 0.2427, BH q 0.5558 over 142 tests (every formation ever tested, the untested at p = 1).
Detected on 2986 bars of 235676; 1680 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 2997 trades, E -0.112R, 90% CI [-0.155, -0.068], PF 0.84, total -334.2R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H4 | 176 | -25.5 | 0.796 | 0 | ok |
| NAS100@H4 | 150 | -7.6 | 0.923 | 0 | ok |
| EURUSD@H4 | 280 | -0.1 | 0.999 | 0 | ok |
| GBPUSD@H4 | 270 | +3.3 | 1.018 | 0 | ok |
| USDJPY@H4 | 241 | +15.2 | 1.097 | 0 | ok |
| BTCUSD@H4 | 104 | +6.4 | 1.097 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| XTIUSD@H4 | 148 | +1.5 | 1.015 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| AUDUSD@H4 | 258 | +12.6 | 1.074 | 0 | ok |
| ETHUSD@H4 | 129 | -31.4 | 0.686 | 0 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| GER40@H4 | 196 | +10.3 | 1.082 | 0 | ok |
| SOLUSD@H4 | 82 | -29.7 | 0.542 | 8 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| US500@H4 | 180 | -4.4 | 0.963 | 0 | ok |
| USDCAD@H4 | 296 | -56.9 | 0.739 | 0 | ok |
| XAGUSD@H4 | 225 | -60.1 | 0.638 | 0 | ok |
| XMRUSD@H4 | 21 | -10.3 | 0.394 | 0 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XRPUSD@H4 | 241 | -157.3 | 0.256 | 7 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |

_Run time 285 s._
