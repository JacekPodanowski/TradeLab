# nas100_turn_of_month_wide · REJECTED

NAS100 turn of the month (last trading day to the third of the next month) (widened) (timing). Claim: with the detected side, 0.5 ATR within 4d.
Tracks: NAS100, AUDUSD, BTCUSD, ETHUSD, EURUSD, GBPUSD, GER40, SOLUSD, US500, USDCAD, USDJPY, XAGUSD, XAUUSD, XMRUSD, XRPUSD, XTIUSD × H1. Tested 2026-10-07, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.05 R, 90% CI top +0.09 < 0.1; as a trade -0.01R after costs on 1558

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1541 | 119 | +0.047 | [+0.006, +0.088] | 0.0595 |
| high | 466 | 105 | +0.020 | [-0.042, +0.083] | 0.5941 |
| low | 761 | 114 | +0.094 | [+0.044, +0.143] | 0.0022 |
| mid | 314 | 102 | -0.027 | [-0.098, +0.044] | 0.5293 |
| long | 1541 | 119 | +0.047 | [+0.006, +0.088] | 0.0595 |
| 1st half | 769 | 66 | +0.083 | [+0.031, +0.135] | 0.0103 |
| 2nd half | 772 | 53 | +0.011 | [-0.052, +0.074] | 0.7696 |
| AUDUSD@H1 | 115 | 115 | +0.078 | [-0.020, +0.177] | 0.1897 |
| BTCUSD@H1 | 99 | 99 | +0.109 | [+0.007, +0.211] | 0.0777 |
| ETHUSD@H1 | 98 | 98 | +0.134 | [+0.033, +0.235] | 0.0294 |
| EURUSD@H1 | 115 | 115 | -0.031 | [-0.135, +0.072] | 0.6175 |
| GBPUSD@H1 | 115 | 115 | -0.107 | [-0.212, -0.002] | 0.0923 |
| GER40@H1 | 111 | 111 | +0.135 | [+0.043, +0.228] | 0.0171 |
| NAS100@H1 | 108 | 108 | +0.062 | [-0.036, +0.161] | 0.2970 |
| SOLUSD@H1 | 47 | 47 | -0.033 | [-0.200, +0.134] | 0.7426 |
| US500@H1 | 108 | 108 | +0.073 | [-0.027, +0.173] | 0.2308 |
| USDCAD@H1 | 115 | 115 | +0.024 | [-0.074, +0.121] | 0.6858 |
| USDJPY@H1 | 115 | 115 | +0.114 | [+0.023, +0.205] | 0.0402 |
| XAGUSD@H1 | 109 | 109 | -0.008 | [-0.113, +0.098] | 0.9041 |
| XAUUSD@H1 | 109 | 109 | +0.076 | [-0.019, +0.171] | 0.1879 |
| XMRUSD@H1 | 14 | 14 | +0.154 | [-0.116, +0.424] | 0.3310 |
| XRPUSD@H1 | 72 | 72 | +0.101 | [-0.022, +0.223] | 0.1757 |
| XTIUSD@H1 | 91 | 91 | -0.061 | [-0.182, +0.061] | 0.4072 |

Target before stop: 63% of events vs 58% baseline (excess +0.051, 90% CI [+0.022, +0.080]).
FDR: p 0.0595, BH q 0.2621 over 140 tests (every formation ever tested, the untested at p = 1).
Detected on 1541 bars of 918587; 1541 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 0.5 ATR, closed at the horizon), after costs: 1558 trades, E -0.015R, 90% CI [-0.057, +0.028], PF 0.95, total -22.7R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@H1 | 109 | +4.3 | 1.157 | 0 | ok |
| AUDUSD@H1 | 116 | +5.0 | 1.159 | 0 | ok |
| BTCUSD@H1 | 101 | -5.5 | 0.814 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| ETHUSD@H1 | 99 | -3.8 | 0.868 | 1 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| EURUSD@H1 | 116 | -7.4 | 0.81 | 0 | ok |
| GBPUSD@H1 | 116 | -16.9 | 0.622 | 0 | ok |
| GER40@H1 | 109 | +20.6 | 1.872 | 3 | ok |
| SOLUSD@H1 | 48 | -15.2 | 0.289 | 0 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| US500@H1 | 109 | +3.5 | 1.125 | 0 | ok |
| USDCAD@H1 | 116 | +3.0 | 1.097 | 0 | ok |
| USDJPY@H1 | 116 | +12.1 | 1.48 | 0 | ok |
| XAGUSD@H1 | 110 | -10.6 | 0.702 | 0 | ok |
| XAUUSD@H1 | 110 | +8.4 | 1.331 | 0 | ok |
| XMRUSD@H1 | 16 | +0.6 | 1.271 | 0 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XRPUSD@H1 | 74 | -15.6 | 0.379 | 0 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |
| XTIUSD@H1 | 93 | -5.2 | 0.831 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 267 s._
