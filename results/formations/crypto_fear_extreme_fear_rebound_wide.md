# crypto_fear_extreme_fear_rebound_wide · REJECTED

Bitcoin and Ether rise in the month after the crypto fear index reads extreme fear (widened) (timing). Claim: with the detected side, 2.0 ATR within 28d.
Tracks: BTCUSD, ETHUSD, AUDUSD, EURJPY, EURUSD, GBPJPY, GBPUSD, GER40, JP225, NAS100, NZDUSD, SOLUSD, UK100, US500, USDCAD, USDCHF, USDJPY, XAGUSD, XAUUSD, XMRUSD, XNGUSD, XRPUSD, XTIUSD × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.29 R, 90% CI top -0.01 < 0.1; as a trade -0.38R after costs on 355

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 127 | 45 | -0.290 | [-0.565, -0.014] | 0.0846 |
| high | 37 | 17 | -0.528 | [-0.927, -0.129] | 0.0344 |
| low | 66 | 31 | -0.137 | [-0.552, +0.278] | 0.5794 |
| mid | 24 | 19 | -0.342 | [-0.865, +0.182] | 0.2726 |
| long | 127 | 45 | -0.290 | [-0.565, -0.014] | 0.0846 |
| 1st half | 61 | 27 | +0.049 | [-0.414, +0.512] | 0.8583 |
| 2nd half | 66 | 18 | -0.602 | [-0.886, -0.319] | 0.0018 |
| BTCUSD@H4 | 41 | 41 | -0.322 | [-0.675, +0.032] | 0.1335 |
| ETHUSD@H4 | 41 | 41 | -0.350 | [-0.698, -0.002] | 0.0980 |
| SOLUSD@H4 | 14 | 14 | -0.212 | [-0.870, +0.445] | 0.5775 |
| XMRUSD@H4 | 7 | 7 | -0.919 | [-1.635, -0.204] | 0.0467 |
| XRPUSD@H4 | 24 | 24 | +0.007 | [-0.492, +0.505] | 0.9815 |

Target before stop: 25% of events vs 35% baseline (excess -0.095, 90% CI [-0.183, -0.006]).
FDR: p 0.0846, BH q - over 529 tests (every formation ever tested, the untested at p = 1).
Detected on 1332 bars of 353605; 127 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 355 trades, E -0.382R, 90% CI [-0.515, -0.250], PF 0.52, total -135.7R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| BTCUSD@H4 | 108 | -39.1 | 0.564 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| ETHUSD@H4 | 110 | -53.8 | 0.432 | 0 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| AUDUSD@H4 | 0 | +0.0 | - | 0 | ok |
| EURJPY@H4 | 0 | +0.0 | - | 0 | ok |
| EURUSD@H4 | 0 | +0.0 | - | 0 | ok |
| GBPJPY@H4 | 0 | +0.0 | - | 0 | ok |
| GBPUSD@H4 | 0 | +0.0 | - | 0 | ok |
| GER40@H4 | 0 | +0.0 | - | 0 | ok |
| JP225@H4 | 0 | +0.0 | - | 0 | ok |
| NAS100@H4 | 0 | +0.0 | - | 0 | ok |
| NZDUSD@H4 | 0 | +0.0 | - | 0 | ok |
| SOLUSD@H4 | 36 | -14.8 | 0.464 | 0 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| UK100@H4 | 0 | +0.0 | - | 0 | ok |
| US500@H4 | 0 | +0.0 | - | 0 | ok |
| USDCAD@H4 | 0 | +0.0 | - | 0 | ok |
| USDCHF@H4 | 0 | +0.0 | - | 0 | ok |
| USDJPY@H4 | 0 | +0.0 | - | 0 | ok |
| XAGUSD@H4 | 0 | +0.0 | - | 0 | ok |
| XAUUSD@H4 | 0 | +0.0 | - | 0 | ok |
| XMRUSD@H4 | 23 | -3.4 | 0.772 | 0 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XNGUSD@H4 | 0 | +0.0 | - | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 6 thin months (2017-07, 2018-07, 2019-03, 2019-04 ...) |
| XRPUSD@H4 | 78 | -24.6 | 0.565 | 0 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |
| XTIUSD@H4 | 0 | +0.0 | - | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 102 s._
