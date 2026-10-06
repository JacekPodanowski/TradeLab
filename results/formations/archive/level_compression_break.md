# level_compression_break · REJECTED

A flat level touched three times, squeezed by rising lows, breaks and runs (breakout). Claim: with the detected side, 1.5 ATR within 20 bars.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD × H1, H4. Tested 2026-10-06, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.01 R, 90% CI top +0.02 < 0.1; as a trade -0.12R after costs on 9539

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 6771 | 2325 | -0.008 | [-0.033, +0.017] | 0.5940 |
| high | 2156 | 1225 | +0.022 | [-0.022, +0.066] | 0.4125 |
| low | 2552 | 1335 | +0.022 | [-0.019, +0.064] | 0.3743 |
| mid | 2063 | 1316 | -0.077 | [-0.121, -0.034] | 0.0035 |
| long | 3470 | 1868 | +0.002 | [-0.033, +0.038] | 0.9143 |
| short | 3301 | 1860 | -0.019 | [-0.055, +0.017] | 0.3831 |
| 1st half | 3385 | 1195 | +0.007 | [-0.029, +0.042] | 0.7641 |
| 2nd half | 3386 | 1130 | -0.023 | [-0.058, +0.013] | 0.2885 |
| BTCUSD@H1 | 792 | 681 | +0.000 | [-0.074, +0.074] | 0.9948 |
| BTCUSD@H4 | 172 | 167 | +0.088 | [-0.066, +0.242] | 0.3458 |
| EURUSD@H1 | 840 | 737 | -0.102 | [-0.168, -0.036] | 0.0117 |
| EURUSD@H4 | 218 | 214 | +0.004 | [-0.134, +0.142] | 0.9643 |
| GBPUSD@H1 | 856 | 739 | -0.018 | [-0.084, +0.048] | 0.6498 |
| GBPUSD@H4 | 192 | 189 | +0.010 | [-0.137, +0.157] | 0.9079 |
| NAS100@H1 | 682 | 590 | +0.036 | [-0.041, +0.112] | 0.4437 |
| NAS100@H4 | 192 | 185 | -0.072 | [-0.216, +0.071] | 0.4051 |
| USDJPY@H1 | 852 | 743 | -0.002 | [-0.069, +0.065] | 0.9556 |
| USDJPY@H4 | 172 | 166 | +0.104 | [-0.050, +0.258] | 0.2675 |
| XAUUSD@H1 | 819 | 707 | -0.014 | [-0.083, +0.056] | 0.7458 |
| XAUUSD@H4 | 176 | 173 | +0.013 | [-0.140, +0.165] | 0.8920 |
| XTIUSD@H1 | 668 | 590 | -0.001 | [-0.077, +0.075] | 0.9792 |
| XTIUSD@H4 | 140 | 137 | +0.082 | [-0.092, +0.256] | 0.4376 |

Target before stop: 39% of events vs 40% baseline (excess -0.003, 90% CI [-0.013, +0.007]).
FDR: p 0.5940, BH q 0.8218 over 128 tests (every formation ever tested, the untested at p = 1).
Detected on 12018 bars of 559060; 6771 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.5 ATR, closed at the horizon), after costs: 9539 trades, E -0.123R, 90% CI [-0.144, -0.102], PF 0.81, total -1172.5R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 1095 | -83.6 | 0.878 | 0 | ok |
| XAUUSD@H4 | 309 | -2.1 | 0.989 | 0 | ok |
| NAS100@H1 | 882 | -23.2 | 0.956 | 1 | ok |
| NAS100@H4 | 310 | -36.7 | 0.814 | 2 | ok |
| EURUSD@H1 | 1090 | -164.1 | 0.775 | 1 | ok |
| EURUSD@H4 | 392 | -42.8 | 0.832 | 1 | ok |
| GBPUSD@H1 | 1103 | -155.2 | 0.787 | 2 | ok |
| GBPUSD@H4 | 323 | -16.5 | 0.917 | 2 | ok |
| USDJPY@H1 | 1214 | -178.2 | 0.779 | 2 | ok |
| USDJPY@H4 | 311 | -3.5 | 0.982 | 0 | ok |
| BTCUSD@H1 | 1105 | -246.2 | 0.674 | 17 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H4 | 219 | -42.7 | 0.716 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| XTIUSD@H1 | 914 | -150.3 | 0.748 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H4 | 272 | -27.3 | 0.843 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 228 s._
