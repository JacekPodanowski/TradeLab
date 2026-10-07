# btc_20d_momentum_wide · REJECTED

Bitcoin's 4-week trend continues for two more weeks (widened) (continuation). Claim: with the detected side, 1.0 ATR within 8d.
Tracks: BTCUSD, AUDUSD, ETHUSD, EURUSD, GBPUSD, GER40, NAS100, SOLUSD, US500, USDCAD, USDJPY, XAGUSD, XAUUSD, XMRUSD, XRPUSD, XTIUSD × H4. Tested 2026-10-07, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.08 < 0.1; as a trade -0.17R after costs on 1220

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 855 | 382 | +0.013 | [-0.049, +0.075] | 0.7233 |
| high | 283 | 165 | -0.026 | [-0.122, +0.070] | 0.6535 |
| low | 386 | 221 | +0.070 | [-0.019, +0.160] | 0.1945 |
| mid | 186 | 134 | -0.045 | [-0.168, +0.078] | 0.5434 |
| long | 420 | 234 | +0.025 | [-0.070, +0.119] | 0.6684 |
| short | 435 | 228 | +0.002 | [-0.090, +0.095] | 0.9659 |
| 1st half | 426 | 226 | +0.025 | [-0.058, +0.108] | 0.6162 |
| 2nd half | 429 | 156 | +0.001 | [-0.091, +0.094] | 0.9789 |
| BTCUSD@H4 | 260 | 260 | +0.080 | [-0.017, +0.177] | 0.1754 |
| ETHUSD@H4 | 250 | 250 | -0.026 | [-0.124, +0.073] | 0.6681 |
| SOLUSD@H4 | 119 | 119 | +0.216 | [+0.075, +0.357] | 0.0125 |
| XMRUSD@H4 | 40 | 40 | -0.040 | [-0.272, +0.191] | 0.7704 |
| XRPUSD@H4 | 186 | 186 | -0.146 | [-0.256, -0.035] | 0.0303 |

Target before stop: 43% of events vs 45% baseline (excess -0.015, 90% CI [-0.048, +0.018]).
FDR: p 0.7233, BH q 0.8869 over 141 tests (every formation ever tested, the untested at p = 1).
Detected on 1459 bars of 235676; 855 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 1220 trades, E -0.165R, 90% CI [-0.231, -0.099], PF 0.69, total -201.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| BTCUSD@H4 | 365 | -27.8 | 0.851 | 32 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| AUDUSD@H4 | 0 | +0.0 | - | 0 | ok |
| ETHUSD@H4 | 348 | -69.3 | 0.651 | 41 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| EURUSD@H4 | 0 | +0.0 | - | 0 | ok |
| GBPUSD@H4 | 0 | +0.0 | - | 0 | ok |
| GER40@H4 | 0 | +0.0 | - | 0 | ok |
| NAS100@H4 | 0 | +0.0 | - | 0 | ok |
| SOLUSD@H4 | 188 | -14.6 | 0.824 | 0 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| US500@H4 | 0 | +0.0 | - | 0 | ok |
| USDCAD@H4 | 0 | +0.0 | - | 0 | ok |
| USDJPY@H4 | 0 | +0.0 | - | 0 | ok |
| XAGUSD@H4 | 0 | +0.0 | - | 0 | ok |
| XAUUSD@H4 | 0 | +0.0 | - | 0 | ok |
| XMRUSD@H4 | 53 | -12.1 | 0.543 | 0 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XRPUSD@H4 | 266 | -77.5 | 0.499 | 5 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |
| XTIUSD@H4 | 0 | +0.0 | - | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 267 s._
