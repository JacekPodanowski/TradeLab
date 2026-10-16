# index_expiry_morning_reversion_wide · REJECTED

3rd-Friday morning reversion after the index option SOQ (widened) (timing). Claim: with the detected side, 1.0 ATR within 150m.
Tracks: NAS100, US500, AUDUSD, BTCUSD, ETHUSD, EURJPY, EURUSD, GBPJPY, GBPUSD, GER40, JP225, NZDUSD, SOLUSD, UK100, USDCAD, USDCHF, USDJPY, XAGUSD, XAUUSD, XMRUSD, XNGUSD, XRPUSD, XTIUSD × M15. Tested 2026-10-16, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: doesn't pay: excess +0.06 R (q 0.329), but as a trade -0.22R after costs, 90% CI top -0.17 < 0 on 2279

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2433 | 120 | +0.061 | [+0.007, +0.115] | 0.0615 |
| high | 834 | 112 | -0.047 | [-0.125, +0.031] | 0.3224 |
| low | 841 | 112 | +0.174 | [+0.107, +0.241] | 0.0000 |
| mid | 758 | 115 | +0.055 | [-0.018, +0.128] | 0.2163 |
| short | 2433 | 120 | +0.061 | [+0.007, +0.115] | 0.0615 |
| 1st half | 1213 | 64 | +0.058 | [-0.010, +0.127] | 0.1600 |
| 2nd half | 1220 | 56 | +0.064 | [-0.020, +0.148] | 0.2104 |
| AUDUSD@M15 | 120 | 120 | +0.243 | [+0.095, +0.390] | 0.0074 |
| BTCUSD@M15 | 104 | 104 | +0.165 | [+0.006, +0.324] | 0.0877 |
| ETHUSD@M15 | 101 | 101 | +0.065 | [-0.099, +0.229] | 0.5104 |
| EURJPY@M15 | 120 | 120 | -0.091 | [-0.242, +0.060] | 0.3194 |
| EURUSD@M15 | 120 | 120 | +0.193 | [+0.043, +0.342] | 0.0350 |
| GBPJPY@M15 | 120 | 120 | +0.023 | [-0.129, +0.176] | 0.8012 |
| GBPUSD@M15 | 120 | 120 | +0.055 | [-0.096, +0.207] | 0.5468 |
| GER40@M15 | 117 | 117 | +0.117 | [-0.035, +0.270] | 0.2041 |
| JP225@M15 | 117 | 117 | +0.165 | [+0.014, +0.316] | 0.0732 |
| NAS100@M15 | 117 | 117 | +0.096 | [-0.058, +0.249] | 0.3025 |
| NZDUSD@M15 | 120 | 120 | +0.101 | [-0.050, +0.252] | 0.2716 |
| SOLUSD@M15 | 48 | 48 | +0.123 | [-0.115, +0.361] | 0.3901 |
| UK100@M15 | 117 | 117 | +0.166 | [+0.014, +0.318] | 0.0723 |
| US500@M15 | 117 | 117 | +0.210 | [+0.058, +0.362] | 0.0241 |
| USDCAD@M15 | 120 | 120 | -0.187 | [-0.336, -0.037] | 0.0405 |
| USDCHF@M15 | 120 | 120 | -0.128 | [-0.278, +0.022] | 0.1593 |
| USDJPY@M15 | 120 | 120 | +0.053 | [-0.098, +0.204] | 0.5618 |
| XAGUSD@M15 | 117 | 117 | +0.103 | [-0.050, +0.256] | 0.2685 |
| XAUUSD@M15 | 117 | 117 | -0.003 | [-0.157, +0.152] | 0.9775 |
| XMRUSD@M15 | 16 | 16 | +0.247 | [-0.169, +0.662] | 0.3147 |
| XNGUSD@M15 | 99 | 99 | -0.114 | [-0.281, +0.053] | 0.2587 |
| XRPUSD@M15 | 65 | 65 | -0.003 | [-0.207, +0.201] | 0.9790 |
| XTIUSD@M15 | 101 | 101 | -0.044 | [-0.210, +0.121] | 0.6584 |

Target before stop: 53% of events vs 50% baseline (excess +0.030, 90% CI [+0.003, +0.057]).
FDR: p 0.0615, BH q 0.3289 over 572 tests (every formation ever tested, the untested at p = 1).
Detected on 2433 bars of 5534786; 2433 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 2279 trades, E -0.224R, 90% CI [-0.277, -0.171], PF 0.64, total -510.4R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M15 | 117 | -6.0 | 0.898 | 0 | ok |
| US500@M15 | 117 | -22.8 | 0.671 | 0 | ok |
| AUDUSD@M15 | 120 | +3.9 | 1.069 | 0 | ok |
| BTCUSD@M15 | 96 | -20.5 | 0.652 | 8 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| ETHUSD@M15 | 81 | -15.7 | 0.682 | 20 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| EURJPY@M15 | 120 | -28.1 | 0.624 | 0 | ok |
| EURUSD@M15 | 120 | +0.4 | 1.007 | 0 | ok |
| GBPJPY@M15 | 120 | -25.7 | 0.653 | 0 | ok |
| GBPUSD@M15 | 120 | -5.4 | 0.913 | 0 | ok |
| GER40@M15 | 117 | +5.8 | 1.108 | 0 | ok |
| JP225@M15 | 116 | -45.3 | 0.421 | 1 | ok |
| NZDUSD@M15 | 120 | -23.2 | 0.676 | 0 | ok |
| SOLUSD@M15 | 29 | -31.4 | 0.071 | 20 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| UK100@M15 | 117 | -5.1 | 0.914 | 0 | ok |
| USDCAD@M15 | 120 | -47.4 | 0.45 | 0 | ok |
| USDCHF@M15 | 120 | -43.8 | 0.476 | 0 | ok |
| USDJPY@M15 | 120 | -13.8 | 0.79 | 0 | ok |
| XAGUSD@M15 | 105 | -69.4 | 0.247 | 12 | ok |
| XAUUSD@M15 | 117 | -7.9 | 0.873 | 0 | ok |
| XMRUSD@M15 | 4 | -5.3 | - | 12 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XNGUSD@M15 | 51 | -54.4 | 0.092 | 49 | 15 of 120 months without bars (2016-04 .. 2017-06); 6 thin months (2017-07, 2018-07, 2019-03, 2019-04 ...) |
| XRPUSD@M15 | 30 | -25.9 | 0.161 | 35 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |
| XTIUSD@M15 | 102 | -23.4 | 0.627 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 141 s._
