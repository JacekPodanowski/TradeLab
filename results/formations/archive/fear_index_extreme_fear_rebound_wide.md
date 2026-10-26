# fear_index_extreme_fear_rebound_wide · NEEDS_MORE_DATA

US stocks rise in the month after CNN's fear index closes in extreme fear (widened) (timing). Claim: with the detected side, 2.0 ATR within 28d.
Tracks: US500, NAS100, AUDUSD, BTCUSD, ETHUSD, EURJPY, EURUSD, GBPJPY, GBPUSD, GER40, JP225, NZDUSD, SOLUSD, UK100, USDCAD, USDCHF, USDJPY, XAGUSD, XAUUSD, XMRUSD, XNGUSD, XRPUSD, XTIUSD × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.17 R, q 0.587; as a trade +0.08R after costs on 1024

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 342 | 19 | +0.168 | [-0.029, +0.365] | 0.1572 |
| high | 167 | 19 | +0.230 | [-0.026, +0.485] | 0.1362 |
| low | 107 | 19 | +0.119 | [-0.201, +0.438] | 0.5273 |
| mid | 68 | 19 | +0.093 | [-0.299, +0.486] | 0.6850 |
| long | 342 | 19 | +0.168 | [-0.029, +0.365] | 0.1572 |
| 1st half | 162 | 9 | +0.236 | [-0.067, +0.539] | 0.1850 |
| 2nd half | 180 | 10 | +0.106 | [-0.195, +0.407] | 0.5343 |
| AUDUSD@H4 | 19 | 19 | +0.247 | [-0.349, +0.843] | 0.4811 |
| EURJPY@H4 | 19 | 19 | +0.469 | [-0.132, +1.070] | 0.1929 |
| EURUSD@H4 | 19 | 19 | -0.096 | [-0.659, +0.467] | 0.7706 |
| GBPJPY@H4 | 19 | 19 | +0.439 | [-0.171, +1.050] | 0.2279 |
| GBPUSD@H4 | 19 | 19 | -0.220 | [-0.757, +0.318] | 0.4879 |
| GER40@H4 | 19 | 19 | +0.017 | [-0.571, +0.605] | 0.9604 |
| JP225@H4 | 19 | 19 | +0.003 | [-0.595, +0.602] | 0.9922 |
| NAS100@H4 | 19 | 19 | +0.383 | [-0.231, +0.997] | 0.2937 |
| NZDUSD@H4 | 19 | 19 | +0.039 | [-0.556, +0.634] | 0.9115 |
| UK100@H4 | 19 | 19 | +0.393 | [-0.217, +1.004] | 0.2789 |
| US500@H4 | 19 | 19 | +0.085 | [-0.520, +0.690] | 0.8104 |
| USDCAD@H4 | 19 | 19 | -0.196 | [-0.738, +0.347] | 0.5391 |
| USDCHF@H4 | 19 | 19 | +0.425 | [-0.180, +1.030] | 0.2390 |
| USDJPY@H4 | 19 | 19 | +0.500 | [-0.097, +1.097] | 0.1633 |
| XAGUSD@H4 | 19 | 19 | +0.031 | [-0.561, +0.622] | 0.9296 |
| XAUUSD@H4 | 19 | 19 | -0.320 | [-0.891, +0.251] | 0.3445 |
| XNGUSD@H4 | 19 | 19 | +0.317 | [-0.298, +0.933] | 0.3827 |
| XTIUSD@H4 | 19 | 19 | +0.503 | [-0.121, +1.127] | 0.1793 |

Target before stop: 42% of events vs 35% baseline (excess +0.067, 90% CI [+0.002, +0.132]).
FDR: p 0.1572, BH q 0.5866 over 529 tests (every formation ever tested, the untested at p = 1).
Detected on 3075 bars of 353605; 342 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1024 trades, E +0.080R, 90% CI [-0.028, +0.189], PF 1.13, total +82.1R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| US500@H4 | 68 | -12.8 | 0.734 | 0 | ok |
| NAS100@H4 | 62 | -9.5 | 0.783 | 0 | ok |
| AUDUSD@H4 | 56 | +10.7 | 1.322 | 0 | ok |
| BTCUSD@H4 | 0 | +0.0 | - | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| ETHUSD@H4 | 0 | +0.0 | - | 0 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| EURJPY@H4 | 46 | +18.3 | 1.786 | 1 | ok |
| EURUSD@H4 | 55 | +18.7 | 1.593 | 0 | ok |
| GBPJPY@H4 | 50 | +18.2 | 1.692 | 1 | ok |
| GBPUSD@H4 | 55 | +14.9 | 1.485 | 0 | ok |
| GER40@H4 | 62 | +6.2 | 1.155 | 1 | ok |
| JP225@H4 | 56 | -7.9 | 0.799 | 0 | ok |
| NZDUSD@H4 | 56 | +21.7 | 1.694 | 0 | ok |
| SOLUSD@H4 | 0 | +0.0 | - | 0 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| UK100@H4 | 65 | +7.6 | 1.195 | 1 | ok |
| USDCAD@H4 | 60 | -14.2 | 0.674 | 0 | ok |
| USDCHF@H4 | 58 | -0.5 | 0.988 | 0 | ok |
| USDJPY@H4 | 47 | +18.3 | 1.722 | 0 | ok |
| XAGUSD@H4 | 54 | -3.9 | 0.884 | 0 | ok |
| XAUUSD@H4 | 60 | -8.2 | 0.806 | 0 | ok |
| XMRUSD@H4 | 0 | +0.0 | - | 0 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XNGUSD@H4 | 54 | +3.6 | 1.131 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 6 thin months (2017-07, 2018-07, 2019-03, 2019-04 ...) |
| XRPUSD@H4 | 0 | +0.0 | - | 0 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |
| XTIUSD@H4 | 60 | +1.0 | 1.025 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 101 s._
