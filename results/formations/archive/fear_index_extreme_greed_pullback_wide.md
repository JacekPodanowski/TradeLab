# fear_index_extreme_greed_pullback_wide · REJECTED

US stocks fall in the month after CNN's fear index closes in extreme greed (widened) (timing). Claim: with the detected side, 2.0 ATR within 28d.
Tracks: US500, NAS100, AUDUSD, BTCUSD, ETHUSD, EURJPY, EURUSD, GBPJPY, GBPUSD, GER40, JP225, NZDUSD, SOLUSD, UK100, USDCAD, USDCHF, USDJPY, XAGUSD, XAUUSD, XMRUSD, XNGUSD, XRPUSD, XTIUSD × H4. Tested 2026-10-14, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: doesn't pay: excess -0.05 R (q 0.962), but as a trade -0.25R after costs, 90% CI top -0.12 < 0 on 444

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 180 | 13 | -0.052 | [-0.236, +0.131] | 0.6189 |
| high | 47 | 10 | +0.008 | [-0.376, +0.392] | 0.9707 |
| low | 105 | 12 | -0.142 | [-0.431, +0.146] | 0.3948 |
| mid | 28 | 11 | +0.184 | [-0.156, +0.523] | 0.3500 |
| short | 180 | 13 | -0.052 | [-0.236, +0.131] | 0.6189 |
| 1st half | 90 | 5 | +0.021 | [-0.299, +0.342] | 0.8938 |
| 2nd half | 90 | 8 | -0.126 | [-0.399, +0.147] | 0.4094 |
| AUDUSD@H4 | 10 | 10 | -0.338 | [-1.068, +0.393] | 0.4188 |
| EURJPY@H4 | 10 | 10 | -0.304 | [-1.036, +0.427] | 0.4652 |
| EURUSD@H4 | 10 | 10 | -0.035 | [-0.874, +0.804] | 0.9405 |
| GBPJPY@H4 | 10 | 10 | -0.687 | [-1.232, -0.141] | 0.0464 |
| GBPUSD@H4 | 10 | 10 | -0.348 | [-1.092, +0.397] | 0.4142 |
| GER40@H4 | 10 | 10 | +0.119 | [-0.702, +0.941] | 0.7962 |
| JP225@H4 | 10 | 10 | -0.533 | [-1.099, +0.033] | 0.1184 |
| NAS100@H4 | 10 | 10 | +0.710 | [-0.171, +1.592] | 0.1735 |
| NZDUSD@H4 | 10 | 10 | +0.277 | [-0.602, +1.157] | 0.5771 |
| UK100@H4 | 10 | 10 | -0.402 | [-1.126, +0.321] | 0.3348 |
| US500@H4 | 10 | 10 | +0.661 | [-0.232, +1.553] | 0.2081 |
| USDCAD@H4 | 10 | 10 | +0.031 | [-0.801, +0.863] | 0.9467 |
| USDCHF@H4 | 10 | 10 | +0.123 | [-0.729, +0.975] | 0.7975 |
| USDJPY@H4 | 10 | 10 | -0.588 | [-1.141, -0.035] | 0.0831 |
| XAGUSD@H4 | 10 | 10 | +0.105 | [-0.754, +0.965] | 0.8276 |
| XAUUSD@H4 | 10 | 10 | +0.428 | [-0.469, +1.324] | 0.4045 |
| XNGUSD@H4 | 10 | 10 | -0.418 | [-0.929, +0.093] | 0.1682 |
| XTIUSD@H4 | 10 | 10 | +0.254 | [-0.529, +1.037] | 0.5671 |

Target before stop: 26% of events vs 29% baseline (excess -0.027, 90% CI [-0.084, +0.029]).
FDR: p 0.6189, BH q 0.9623 over 546 tests (every formation ever tested, the untested at p = 1).
Detected on 1488 bars of 354306; 180 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 444 trades, E -0.248R, 90% CI [-0.375, -0.121], PF 0.67, total -110.0R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| US500@H4 | 27 | -9.2 | 0.571 | 0 | ok |
| NAS100@H4 | 28 | +0.2 | 1.009 | 0 | ok |
| AUDUSD@H4 | 28 | +3.4 | 1.204 | 0 | ok |
| BTCUSD@H4 | 0 | +0.0 | - | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| ETHUSD@H4 | 0 | +0.0 | - | 0 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| EURJPY@H4 | 31 | -15.7 | 0.404 | 0 | ok |
| EURUSD@H4 | 25 | -2.6 | 0.847 | 0 | ok |
| GBPJPY@H4 | 24 | -16.4 | 0.23 | 0 | ok |
| GBPUSD@H4 | 23 | -1.3 | 0.916 | 0 | ok |
| GER40@H4 | 26 | -2.1 | 0.883 | 0 | ok |
| JP225@H4 | 25 | -11.4 | 0.451 | 0 | ok |
| NZDUSD@H4 | 23 | +6.7 | 1.542 | 0 | ok |
| SOLUSD@H4 | 0 | +0.0 | - | 0 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| UK100@H4 | 24 | -4.4 | 0.751 | 0 | ok |
| USDCAD@H4 | 24 | -8.8 | 0.533 | 0 | ok |
| USDCHF@H4 | 18 | -3.8 | 0.709 | 0 | ok |
| USDJPY@H4 | 33 | -14.7 | 0.456 | 0 | ok |
| XAGUSD@H4 | 20 | -0.3 | 0.976 | 0 | ok |
| XAUUSD@H4 | 22 | +0.2 | 1.011 | 0 | ok |
| XMRUSD@H4 | 0 | +0.0 | - | 0 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XNGUSD@H4 | 25 | -21.2 | 0.168 | 1 | 15 of 120 months without bars (2016-04 .. 2017-06); 6 thin months (2017-07, 2018-07, 2019-03, 2019-04 ...) |
| XRPUSD@H4 | 0 | +0.0 | - | 0 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |
| XTIUSD@H4 | 18 | -8.3 | 0.423 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 76 s._
