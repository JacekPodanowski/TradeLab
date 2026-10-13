# d1_breakout_reading_fade · REJECTED

Daily breakout reading fade (reversal of the Kurosawa D1 breakout analyzer) (reversal). Claim: against the detected side, 1.0 ATR within 30 bars.
Tracks: EURUSD, GBPUSD, USDJPY, AUDUSD, NZDUSD, USDCAD, USDCHF, EURJPY, GBPJPY × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.04 R, 90% CI top +0.01 < 0.1; as a trade -0.10R after costs on 3942

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1549 | 946 | -0.036 | [-0.083, +0.011] | 0.2055 |
| high | 563 | 382 | -0.075 | [-0.152, +0.002] | 0.1111 |
| low | 533 | 401 | -0.052 | [-0.129, +0.025] | 0.2685 |
| mid | 453 | 366 | +0.031 | [-0.050, +0.112] | 0.5255 |
| long | 723 | 522 | -0.065 | [-0.131, +0.002] | 0.1089 |
| short | 826 | 621 | -0.011 | [-0.072, +0.051] | 0.7756 |
| 1st half | 774 | 502 | -0.060 | [-0.128, +0.007] | 0.1382 |
| 2nd half | 775 | 444 | -0.011 | [-0.077, +0.054] | 0.7731 |
| AUDUSD@H4 | 179 | 179 | -0.067 | [-0.192, +0.057] | 0.3720 |
| EURJPY@H4 | 160 | 160 | -0.050 | [-0.182, +0.082] | 0.5329 |
| EURUSD@H4 | 171 | 171 | -0.046 | [-0.172, +0.081] | 0.5507 |
| GBPJPY@H4 | 165 | 165 | -0.031 | [-0.160, +0.099] | 0.6943 |
| GBPUSD@H4 | 180 | 180 | -0.042 | [-0.166, +0.081] | 0.5720 |
| NZDUSD@H4 | 176 | 176 | -0.015 | [-0.140, +0.110] | 0.8411 |
| USDCAD@H4 | 174 | 174 | -0.088 | [-0.213, +0.037] | 0.2481 |
| USDCHF@H4 | 169 | 169 | +0.038 | [-0.089, +0.164] | 0.6238 |
| USDJPY@H4 | 175 | 175 | -0.020 | [-0.146, +0.106] | 0.7943 |

Target before stop: 48% of events vs 50% baseline (excess -0.018, 90% CI [-0.042, +0.005]).
FDR: p 0.2055, BH q 0.6565 over 524 tests (every formation ever tested, the untested at p = 1).
Detected on 3733 bars of 152521; 1549 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 3942 trades, E -0.097R, 90% CI [-0.137, -0.057], PF 0.82, total -382.4R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| EURUSD@H4 | 424 | -27.2 | 0.879 | 1 | ok |
| GBPUSD@H4 | 439 | -42.4 | 0.822 | 1 | ok |
| USDJPY@H4 | 462 | -42.7 | 0.83 | 0 | ok |
| AUDUSD@H4 | 447 | -28.8 | 0.879 | 1 | ok |
| NZDUSD@H4 | 467 | -23.7 | 0.903 | 1 | ok |
| USDCAD@H4 | 436 | -32.5 | 0.861 | 1 | ok |
| USDCHF@H4 | 425 | -84.3 | 0.698 | 1 | ok |
| EURJPY@H4 | 400 | -64.0 | 0.723 | 0 | ok |
| GBPJPY@H4 | 442 | -36.8 | 0.844 | 1 | ok |

_Run time 43 s._
