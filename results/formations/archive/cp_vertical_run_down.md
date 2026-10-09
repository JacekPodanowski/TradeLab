# cp_vertical_run_down · REJECTED

Vertical run down ends (chart-pattern catalogue, #69) (reversal). Claim: with the detected side, 1.0 ATR within 1d.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD, US500, GER40 × H1, H4. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.03 R, 90% CI top -0.01 < 0.1; as a trade -0.12R after costs on 7281

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 6038 | 2204 | -0.034 | [-0.057, -0.010] | 0.0173 |
| high | 2545 | 1260 | -0.012 | [-0.047, +0.022] | 0.5560 |
| low | 1757 | 1072 | -0.057 | [-0.099, -0.015] | 0.0247 |
| mid | 1736 | 1155 | -0.041 | [-0.084, +0.001] | 0.1075 |
| long | 6038 | 2204 | -0.034 | [-0.057, -0.010] | 0.0173 |
| 1st half | 3019 | 1184 | -0.054 | [-0.086, -0.022] | 0.0054 |
| 2nd half | 3019 | 1020 | -0.013 | [-0.047, +0.021] | 0.5163 |
| BTCUSD@H1 | 458 | 458 | -0.104 | [-0.180, -0.028] | 0.0244 |
| BTCUSD@H4 | 127 | 127 | -0.063 | [-0.200, +0.074] | 0.4487 |
| EURUSD@H1 | 590 | 590 | -0.040 | [-0.106, +0.027] | 0.3279 |
| EURUSD@H4 | 141 | 141 | +0.017 | [-0.114, +0.148] | 0.8289 |
| GBPUSD@H1 | 571 | 571 | -0.032 | [-0.099, +0.036] | 0.4408 |
| GBPUSD@H4 | 151 | 151 | +0.099 | [-0.028, +0.225] | 0.1985 |
| GER40@H1 | 560 | 560 | -0.073 | [-0.141, -0.004] | 0.0819 |
| GER40@H4 | 157 | 157 | +0.041 | [-0.088, +0.169] | 0.6010 |
| NAS100@H1 | 543 | 543 | -0.076 | [-0.146, -0.007] | 0.0720 |
| NAS100@H4 | 153 | 153 | +0.019 | [-0.112, +0.151] | 0.8076 |
| US500@H1 | 524 | 524 | -0.068 | [-0.140, +0.003] | 0.1157 |
| US500@H4 | 141 | 141 | +0.045 | [-0.090, +0.180] | 0.5783 |
| USDJPY@H1 | 550 | 550 | +0.003 | [-0.067, +0.072] | 0.9480 |
| USDJPY@H4 | 134 | 134 | -0.045 | [-0.179, +0.089] | 0.5790 |
| XAUUSD@H1 | 506 | 506 | -0.003 | [-0.073, +0.068] | 0.9473 |
| XAUUSD@H4 | 131 | 131 | -0.119 | [-0.255, +0.016] | 0.1472 |
| XTIUSD@H1 | 468 | 468 | +0.014 | [-0.061, +0.089] | 0.7544 |
| XTIUSD@H4 | 133 | 133 | -0.056 | [-0.195, +0.083] | 0.5062 |

Target before stop: 46% of events vs 48% baseline (excess -0.013, 90% CI [-0.025, -0.001]).
FDR: p 0.0173, BH q 0.1452 over 202 tests (every formation ever tested, the untested at p = 1).
Detected on 6939 bars of 721882; 6038 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 7281 trades, E -0.120R, 90% CI [-0.141, -0.099], PF 0.77, total -875.1R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 596 | -63.6 | 0.794 | 2 | ok |
| XAUUSD@H4 | 178 | -32.0 | 0.653 | 0 | ok |
| NAS100@H1 | 642 | -94.9 | 0.724 | 1 | ok |
| NAS100@H4 | 191 | +2.5 | 1.03 | 0 | ok |
| EURUSD@H1 | 705 | -76.4 | 0.798 | 0 | ok |
| EURUSD@H4 | 178 | -7.1 | 0.916 | 1 | ok |
| GBPUSD@H1 | 684 | -90.7 | 0.758 | 1 | ok |
| GBPUSD@H4 | 189 | +15.3 | 1.201 | 1 | ok |
| USDJPY@H1 | 677 | -46.8 | 0.865 | 2 | ok |
| USDJPY@H4 | 172 | -8.5 | 0.899 | 2 | ok |
| BTCUSD@H1 | 536 | -137.1 | 0.574 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H4 | 130 | -28.9 | 0.624 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| XTIUSD@H1 | 570 | -50.7 | 0.825 | 2 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H4 | 170 | -17.5 | 0.791 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| US500@H1 | 642 | -137.0 | 0.609 | 0 | ok |
| US500@H4 | 174 | -13.1 | 0.839 | 0 | ok |
| GER40@H1 | 656 | -93.9 | 0.738 | 2 | ok |
| GER40@H4 | 191 | +5.3 | 1.064 | 1 | ok |

_Run time 363 s._
