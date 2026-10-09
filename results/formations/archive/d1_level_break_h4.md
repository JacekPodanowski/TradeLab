# d1_level_break_h4 · NEEDS_MORE_DATA

An H4 close beyond a daily level touched three times, in the daily trend, runs (breakout). Claim: with the detected side, 2.0 ATR within 30 bars.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD × H4. Tested 2026-10-06, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.08 R, q 0.405; as a trade -0.01R after costs on 1368

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 665 | 579 | +0.082 | [-0.009, +0.173] | 0.1392 |
| high | 208 | 187 | +0.027 | [-0.132, +0.185] | 0.7800 |
| low | 275 | 255 | +0.141 | [-0.003, +0.284] | 0.1067 |
| mid | 182 | 174 | +0.056 | [-0.120, +0.232] | 0.6022 |
| long | 352 | 328 | +0.040 | [-0.087, +0.167] | 0.6062 |
| short | 313 | 285 | +0.129 | [-0.006, +0.264] | 0.1163 |
| 1st half | 332 | 297 | +0.203 | [+0.071, +0.335] | 0.0116 |
| 2nd half | 333 | 282 | -0.039 | [-0.164, +0.085] | 0.6031 |
| BTCUSD@H4 | 68 | 68 | +0.184 | [-0.117, +0.484] | 0.3118 |
| EURUSD@H4 | 114 | 114 | +0.095 | [-0.130, +0.320] | 0.4870 |
| GBPUSD@H4 | 138 | 138 | +0.176 | [-0.029, +0.381] | 0.1583 |
| NAS100@H4 | 63 | 63 | +0.067 | [-0.241, +0.374] | 0.7180 |
| USDJPY@H4 | 118 | 118 | +0.023 | [-0.198, +0.244] | 0.8635 |
| XAUUSD@H4 | 88 | 88 | +0.055 | [-0.195, +0.304] | 0.7167 |
| XTIUSD@H4 | 76 | 76 | -0.065 | [-0.334, +0.205] | 0.6904 |

Target before stop: 36% of events vs 34% baseline (excess +0.027, 90% CI [-0.004, +0.057]).
FDR: p 0.1392, BH q 0.4045 over 128 tests (every formation ever tested, the untested at p = 1).
Detected on 1288 bars of 113836; 665 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1368 trades, E -0.007R, 90% CI [-0.070, +0.056], PF 0.99, total -9.2R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H4 | 176 | -26.4 | 0.791 | 0 | ok |
| NAS100@H4 | 150 | -9.9 | 0.905 | 0 | ok |
| EURUSD@H4 | 280 | -0.8 | 0.996 | 0 | ok |
| GBPUSD@H4 | 269 | +5.2 | 1.029 | 0 | ok |
| USDJPY@H4 | 241 | +16.8 | 1.106 | 0 | ok |
| BTCUSD@H4 | 104 | +5.5 | 1.082 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| XTIUSD@H4 | 148 | +0.5 | 1.005 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 108 s._
