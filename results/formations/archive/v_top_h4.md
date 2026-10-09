# v_top_h4 · NEEDS_MORE_DATA

V top on H4 (straight rally, apex, right side retraces 38.2%) (reversal). Claim: with the detected side, 2.0 ATR within 30 bars.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD × H4. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.08 R, q 0.425; as a trade -0.05R after costs on 1260

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 789 | 639 | +0.078 | [-0.008, +0.163] | 0.1356 |
| high | 287 | 257 | +0.209 | [+0.058, +0.361] | 0.0235 |
| low | 278 | 252 | +0.051 | [-0.088, +0.189] | 0.5446 |
| mid | 224 | 203 | -0.058 | [-0.210, +0.094] | 0.5267 |
| short | 789 | 639 | +0.078 | [-0.008, +0.163] | 0.1356 |
| 1st half | 394 | 329 | +0.058 | [-0.065, +0.180] | 0.4368 |
| 2nd half | 395 | 310 | +0.097 | [-0.022, +0.217] | 0.1807 |
| BTCUSD@H4 | 121 | 121 | +0.172 | [-0.052, +0.396] | 0.2061 |
| EURUSD@H4 | 115 | 115 | +0.032 | [-0.186, +0.250] | 0.8090 |
| GBPUSD@H4 | 108 | 108 | -0.128 | [-0.347, +0.092] | 0.3380 |
| NAS100@H4 | 116 | 116 | -0.013 | [-0.222, +0.196] | 0.9170 |
| USDJPY@H4 | 104 | 104 | +0.132 | [-0.101, +0.365] | 0.3493 |
| XAUUSD@H4 | 118 | 118 | +0.241 | [+0.020, +0.462] | 0.0730 |
| XTIUSD@H4 | 107 | 107 | +0.092 | [-0.135, +0.319] | 0.5031 |

Target before stop: 34% of events vs 32% baseline (excess +0.023, 90% CI [-0.005, +0.051]).
FDR: p 0.1356, BH q 0.4252 over 155 tests (every formation ever tested, the untested at p = 1).
Detected on 1250 bars of 114465; 789 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1260 trades, E -0.049R, 90% CI [-0.116, +0.018], PF 0.93, total -61.6R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H4 | 185 | +5.6 | 1.046 | 0 | ok |
| NAS100@H4 | 197 | -38.1 | 0.734 | 1 | ok |
| EURUSD@H4 | 192 | +25.0 | 1.204 | 1 | ok |
| GBPUSD@H4 | 184 | -11.5 | 0.91 | 0 | ok |
| USDJPY@H4 | 175 | -14.1 | 0.887 | 0 | ok |
| BTCUSD@H4 | 151 | -1.5 | 0.986 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| XTIUSD@H4 | 176 | -26.9 | 0.788 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 75 s._
