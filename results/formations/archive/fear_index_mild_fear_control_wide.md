# fear_index_mild_fear_control_wide · REJECTED

Mild fear (CNN index 25 to 40) does not mark a buying chance in US stocks (widened) (timing). Claim: with the detected side, 2.0 ATR within 28d.
Tracks: US500, NAS100, AUDUSD, BTCUSD, ETHUSD, EURJPY, EURUSD, GBPJPY, GBPUSD, GER40, JP225, NZDUSD, SOLUSD, UK100, USDCAD, USDCHF, USDJPY, XAGUSD, XAUUSD, XMRUSD, XNGUSD, XRPUSD, XTIUSD × H4. Tested 2026-10-15, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.09 R, 90% CI top +0.07 < 0.1; as a trade +0.00R after costs on 1657

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 594 | 38 | -0.094 | [-0.261, +0.073] | 0.3478 |
| high | 235 | 34 | -0.163 | [-0.426, +0.101] | 0.3039 |
| low | 218 | 36 | -0.090 | [-0.302, +0.122] | 0.4795 |
| mid | 141 | 35 | +0.013 | [-0.222, +0.249] | 0.9233 |
| long | 594 | 38 | -0.094 | [-0.261, +0.073] | 0.3478 |
| 1st half | 288 | 21 | -0.088 | [-0.347, +0.172] | 0.5675 |
| 2nd half | 306 | 17 | -0.100 | [-0.333, +0.133] | 0.4634 |
| AUDUSD@H4 | 33 | 33 | -0.067 | [-0.478, +0.343] | 0.7824 |
| EURJPY@H4 | 33 | 33 | +0.317 | [-0.133, +0.767] | 0.2421 |
| EURUSD@H4 | 33 | 33 | -0.022 | [-0.442, +0.398] | 0.9292 |
| GBPJPY@H4 | 33 | 33 | +0.111 | [-0.328, +0.550] | 0.6711 |
| GBPUSD@H4 | 33 | 33 | +0.197 | [-0.238, +0.631] | 0.4487 |
| GER40@H4 | 33 | 33 | -0.199 | [-0.609, +0.211] | 0.4164 |
| JP225@H4 | 33 | 33 | -0.159 | [-0.565, +0.247] | 0.5123 |
| NAS100@H4 | 33 | 33 | -0.571 | [-0.936, -0.206] | 0.0125 |
| NZDUSD@H4 | 33 | 33 | -0.152 | [-0.562, +0.257] | 0.5324 |
| UK100@H4 | 33 | 33 | -0.227 | [-0.643, +0.188] | 0.3613 |
| US500@H4 | 33 | 33 | -0.281 | [-0.688, +0.125] | 0.2491 |
| USDCAD@H4 | 33 | 33 | -0.457 | [-0.825, -0.089] | 0.0436 |
| USDCHF@H4 | 33 | 33 | +0.054 | [-0.368, +0.476] | 0.8298 |
| USDJPY@H4 | 33 | 33 | -0.034 | [-0.464, +0.395] | 0.8935 |
| XAGUSD@H4 | 33 | 33 | -0.054 | [-0.481, +0.372] | 0.8305 |
| XAUUSD@H4 | 33 | 33 | +0.114 | [-0.320, +0.549] | 0.6592 |
| XNGUSD@H4 | 33 | 33 | +0.151 | [-0.292, +0.593] | 0.5685 |
| XTIUSD@H4 | 33 | 33 | -0.412 | [-0.798, -0.025] | 0.0808 |

Target before stop: 33% of events vs 35% baseline (excess -0.021, 90% CI [-0.076, +0.035]).
FDR: p 0.3478, BH q - over 557 tests (every formation ever tested, the untested at p = 1).
Detected on 5141 bars of 356409; 594 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1657 trades, E +0.004R, 90% CI [-0.078, +0.086], PF 1.01, total +6.6R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| US500@H4 | 99 | -16.5 | 0.765 | 0 | ok |
| NAS100@H4 | 96 | -12.3 | 0.816 | 0 | ok |
| AUDUSD@H4 | 89 | +9.9 | 1.18 | 0 | ok |
| BTCUSD@H4 | 0 | +0.0 | - | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| ETHUSD@H4 | 0 | +0.0 | - | 0 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| EURJPY@H4 | 89 | +23.6 | 1.449 | 0 | ok |
| EURUSD@H4 | 86 | +1.0 | 1.017 | 0 | ok |
| GBPJPY@H4 | 97 | +11.7 | 1.189 | 0 | ok |
| GBPUSD@H4 | 89 | -4.9 | 0.922 | 0 | ok |
| GER40@H4 | 100 | -6.5 | 0.904 | 0 | ok |
| JP225@H4 | 95 | -11.3 | 0.829 | 0 | ok |
| NZDUSD@H4 | 80 | +12.4 | 1.24 | 0 | ok |
| SOLUSD@H4 | 0 | +0.0 | - | 0 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| UK100@H4 | 92 | -2.6 | 0.956 | 0 | ok |
| USDCAD@H4 | 88 | +6.8 | 1.12 | 0 | ok |
| USDCHF@H4 | 88 | -3.6 | 0.941 | 0 | ok |
| USDJPY@H4 | 86 | +28.1 | 1.555 | 0 | ok |
| XAGUSD@H4 | 85 | -17.2 | 0.693 | 0 | ok |
| XAUUSD@H4 | 87 | +20.3 | 1.418 | 0 | ok |
| XMRUSD@H4 | 0 | +0.0 | - | 0 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XNGUSD@H4 | 111 | -28.0 | 0.609 | 1 | 15 of 120 months without bars (2016-04 .. 2017-06); 6 thin months (2017-07, 2018-07, 2019-03, 2019-04 ...) |
| XRPUSD@H4 | 0 | +0.0 | - | 0 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |
| XTIUSD@H4 | 100 | -4.2 | 0.937 | 1 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 123 s._
