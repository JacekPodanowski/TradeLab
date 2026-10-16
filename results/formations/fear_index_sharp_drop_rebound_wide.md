# fear_index_sharp_drop_rebound_wide · NEEDS_MORE_DATA

A sudden fall of the CNN Fear & Greed Index (8+ points in a day) is followed by a US stock rebound (widened) (timing). Claim: with the detected side, 2.0 ATR within 28d.
Tracks: US500, NAS100, AUDUSD, BTCUSD, ETHUSD, EURJPY, EURUSD, GBPJPY, GBPUSD, GER40, JP225, NZDUSD, SOLUSD, UK100, USDCAD, USDCHF, USDJPY, XAGUSD, XAUUSD, XMRUSD, XNGUSD, XRPUSD, XTIUSD × H4. Tested 2026-10-16, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess -0.01 R, q -; as a trade +0.04R after costs on 896

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 576 | 32 | -0.013 | [-0.179, +0.154] | 0.8994 |
| high | 244 | 32 | +0.031 | [-0.172, +0.233] | 0.7987 |
| low | 208 | 31 | -0.067 | [-0.335, +0.200] | 0.6726 |
| mid | 124 | 30 | -0.006 | [-0.288, +0.276] | 0.9723 |
| long | 576 | 32 | -0.013 | [-0.179, +0.154] | 0.8994 |
| 1st half | 288 | 16 | +0.044 | [-0.198, +0.286] | 0.7540 |
| 2nd half | 288 | 16 | -0.069 | [-0.321, +0.182] | 0.6369 |
| AUDUSD@H4 | 32 | 32 | -0.091 | [-0.513, +0.330] | 0.7158 |
| EURJPY@H4 | 32 | 32 | -0.123 | [-0.555, +0.309] | 0.6331 |
| EURUSD@H4 | 32 | 32 | +0.177 | [-0.272, +0.626] | 0.5091 |
| GBPJPY@H4 | 32 | 32 | +0.028 | [-0.403, +0.460] | 0.9118 |
| GBPUSD@H4 | 32 | 32 | +0.084 | [-0.361, +0.528] | 0.7515 |
| GER40@H4 | 32 | 32 | -0.201 | [-0.611, +0.210] | 0.4136 |
| JP225@H4 | 32 | 32 | -0.235 | [-0.643, +0.173] | 0.3367 |
| NAS100@H4 | 32 | 32 | -0.129 | [-0.555, +0.297] | 0.6114 |
| NZDUSD@H4 | 32 | 32 | +0.056 | [-0.383, +0.495] | 0.8294 |
| UK100@H4 | 32 | 32 | -0.050 | [-0.474, +0.374] | 0.8425 |
| US500@H4 | 32 | 32 | -0.404 | [-0.799, -0.009] | 0.0928 |
| USDCAD@H4 | 32 | 32 | -0.155 | [-0.579, +0.268] | 0.5381 |
| USDCHF@H4 | 32 | 32 | +0.047 | [-0.391, +0.484] | 0.8581 |
| USDJPY@H4 | 32 | 32 | -0.288 | [-0.701, +0.125] | 0.2461 |
| XAGUSD@H4 | 32 | 32 | +0.445 | [+0.003, +0.888] | 0.0979 |
| XAUUSD@H4 | 32 | 32 | +0.177 | [-0.273, +0.626] | 0.5105 |
| XNGUSD@H4 | 32 | 32 | +0.568 | [+0.110, +1.027] | 0.0437 |
| XTIUSD@H4 | 32 | 32 | -0.132 | [-0.563, +0.299] | 0.6078 |

Target before stop: 36% of events vs 35% baseline (excess +0.003, 90% CI [-0.052, +0.059]).
FDR: p 0.8994, BH q - over 575 tests (every formation ever tested, the untested at p = 1).
Detected on 1080 bars of 356409; 576 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 896 trades, E +0.037R, 90% CI [-0.075, +0.148], PF 1.06, total +32.7R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| US500@H4 | 54 | -10.6 | 0.722 | 0 | ok |
| NAS100@H4 | 53 | +2.6 | 1.079 | 0 | ok |
| AUDUSD@H4 | 47 | +1.3 | 1.042 | 0 | ok |
| BTCUSD@H4 | 0 | +0.0 | - | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| ETHUSD@H4 | 0 | +0.0 | - | 0 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| EURJPY@H4 | 45 | +9.4 | 1.346 | 1 | ok |
| EURUSD@H4 | 47 | +10.0 | 1.328 | 0 | ok |
| GBPJPY@H4 | 47 | +10.1 | 1.38 | 1 | ok |
| GBPUSD@H4 | 50 | +1.3 | 1.039 | 0 | ok |
| GER40@H4 | 52 | -15.8 | 0.598 | 1 | ok |
| JP225@H4 | 49 | -9.8 | 0.724 | 0 | ok |
| NZDUSD@H4 | 49 | +4.9 | 1.158 | 0 | ok |
| SOLUSD@H4 | 0 | +0.0 | - | 0 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| UK100@H4 | 54 | -1.5 | 0.957 | 1 | ok |
| USDCAD@H4 | 52 | -0.4 | 0.988 | 0 | ok |
| USDCHF@H4 | 54 | +13.9 | 1.401 | 0 | ok |
| USDJPY@H4 | 51 | +10.0 | 1.318 | 0 | ok |
| XAGUSD@H4 | 49 | -0.4 | 0.986 | 0 | ok |
| XAUUSD@H4 | 45 | +8.8 | 1.327 | 0 | ok |
| XMRUSD@H4 | 0 | +0.0 | - | 0 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XNGUSD@H4 | 48 | +1.6 | 1.064 | 1 | 15 of 120 months without bars (2016-04 .. 2017-06); 6 thin months (2017-07, 2018-07, 2019-03, 2019-04 ...) |
| XRPUSD@H4 | 0 | +0.0 | - | 0 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |
| XTIUSD@H4 | 50 | -2.6 | 0.922 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 112 s._
