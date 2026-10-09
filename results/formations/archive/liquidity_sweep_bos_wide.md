# liquidity_sweep_bos_wide · REJECTED

Liquidity sweep then break of structure (ICT-style) (widened) (reversal). Claim: with the detected side, 1.0 ATR within 100m.
Tracks: NAS100, XAUUSD, EURUSD, AUDUSD, BTCUSD, ETHUSD, GBPUSD, GER40, SOLUSD, US500, USDCAD, USDJPY, XAGUSD, XMRUSD, XRPUSD, XTIUSD × M5. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.01 R, 90% CI top +0.09 < 0.1; as a trade -0.27R after costs on 317

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 324 | 288 | -0.005 | [-0.100, +0.089] | 0.9244 |
| high | 174 | 156 | +0.044 | [-0.084, +0.172] | 0.5681 |
| low | 56 | 54 | -0.137 | [-0.367, +0.094] | 0.3251 |
| mid | 94 | 91 | -0.019 | [-0.194, +0.156] | 0.8568 |
| long | 145 | 131 | -0.020 | [-0.167, +0.126] | 0.8180 |
| short | 179 | 174 | +0.007 | [-0.117, +0.130] | 0.9284 |
| 1st half | 162 | 148 | -0.036 | [-0.166, +0.093] | 0.6414 |
| 2nd half | 162 | 140 | +0.026 | [-0.112, +0.163] | 0.7579 |
| AUDUSD@M5 | 14 | 14 | -0.286 | [-0.757, +0.185] | 0.3019 |
| BTCUSD@M5 | 25 | 25 | +0.037 | [-0.314, +0.388] | 0.8584 |
| ETHUSD@M5 | 13 | 13 | -0.079 | [-0.596, +0.437] | 0.7891 |
| EURUSD@M5 | 24 | 24 | -0.492 | [-0.797, -0.186] | 0.0112 |
| GBPUSD@M5 | 23 | 23 | +0.390 | [+0.056, +0.725] | 0.0576 |
| GER40@M5 | 22 | 22 | +0.276 | [-0.086, +0.638] | 0.2034 |
| NAS100@M5 | 44 | 44 | +0.222 | [-0.028, +0.473] | 0.1431 |
| SOLUSD@M5 | 4 | 4 | +0.491 | [-0.739, +1.721] | 0.4167 |
| US500@M5 | 31 | 30 | +0.230 | [-0.080, +0.540] | 0.2171 |
| USDCAD@M5 | 23 | 23 | -0.312 | [-0.665, +0.041] | 0.1435 |
| USDJPY@M5 | 17 | 17 | -0.060 | [-0.498, +0.377] | 0.8124 |
| XAGUSD@M5 | 23 | 22 | -0.133 | [-0.477, +0.211] | 0.5122 |
| XAUUSD@M5 | 25 | 25 | -0.273 | [-0.609, +0.062] | 0.1756 |
| XMRUSD@M5 | 1 | 1 | -1.070 | - | - |
| XRPUSD@M5 | 4 | 4 | +0.547 | [-0.612, +1.705] | 0.3479 |
| XTIUSD@M5 | 31 | 30 | -0.090 | [-0.409, +0.229] | 0.6349 |

Target before stop: 50% of events vs 50% baseline (excess -0.002, 90% CI [-0.049, +0.045]).
FDR: p 0.9244, BH q - over 153 tests (every formation ever tested, the untested at p = 1).
Detected on 324 bars of 10891596; 324 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 317 trades, E -0.268R, 90% CI [-0.358, -0.178], PF 0.56, total -84.9R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M5 | 44 | +7.6 | 1.485 | 0 | ok |
| XAUUSD@M5 | 25 | -11.0 | 0.386 | 0 | ok |
| EURUSD@M5 | 23 | -15.0 | 0.226 | 0 | ok |
| AUDUSD@M5 | 14 | -8.3 | 0.277 | 0 | ok |
| BTCUSD@M5 | 21 | -3.3 | 0.712 | 4 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| ETHUSD@M5 | 13 | -6.7 | 0.312 | 0 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| GBPUSD@M5 | 23 | +2.5 | 1.272 | 0 | ok |
| GER40@M5 | 21 | +3.2 | 1.426 | 0 | ok |
| SOLUSD@M5 | 3 | -0.8 | 0.452 | 1 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| US500@M5 | 32 | -2.5 | 0.852 | 0 | ok |
| USDCAD@M5 | 23 | -12.5 | 0.32 | 0 | ok |
| USDJPY@M5 | 18 | -8.2 | 0.384 | 0 | ok |
| XAGUSD@M5 | 22 | -15.5 | 0.135 | 1 | ok |
| XMRUSD@M5 | 0 | +0.0 | - | 1 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XRPUSD@M5 | 4 | -2.8 | - | 0 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |
| XTIUSD@M5 | 31 | -11.6 | 0.398 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 250 s._
