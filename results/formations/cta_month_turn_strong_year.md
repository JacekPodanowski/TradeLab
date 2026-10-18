# cta_month_turn_strong_year · NEEDS_MORE_DATA

The month turn in a strong year: the monthly trend books rebalance with it (continuation). Claim: with the detected side, 0.5 ATR within 3d.
Tracks: NAS100, US500, GER40, UK100, JP225, XAUUSD, XAGUSD, XTIUSD, EURUSD, GBPUSD, USDJPY, AUDUSD, USDCAD, USDCHF, NZDUSD × H1. Tested 2026-10-18, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.06 R, q 0.409; as a trade +0.02R after costs on 635

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 674 | 115 | +0.065 | [+0.001, +0.128] | 0.0931 |
| high | 241 | 76 | -0.003 | [-0.102, +0.095] | 0.9562 |
| low | 294 | 90 | +0.121 | [+0.042, +0.199] | 0.0125 |
| mid | 139 | 74 | +0.063 | [-0.039, +0.166] | 0.3070 |
| long | 523 | 111 | +0.084 | [+0.017, +0.151] | 0.0390 |
| short | 151 | 88 | -0.004 | [-0.111, +0.104] | 0.9556 |
| 1st half | 335 | 61 | +0.127 | [+0.057, +0.197] | 0.0035 |
| 2nd half | 339 | 54 | +0.003 | [-0.099, +0.105] | 0.9636 |
| AUDUSD@H1 | 30 | 30 | -0.033 | [-0.224, +0.158] | 0.7687 |
| EURUSD@H1 | 51 | 51 | -0.042 | [-0.187, +0.103] | 0.6297 |
| GBPUSD@H1 | 48 | 48 | -0.044 | [-0.193, +0.105] | 0.6196 |
| GER40@H1 | 61 | 61 | +0.128 | [+0.004, +0.253] | 0.0893 |
| JP225@H1 | 52 | 52 | +0.162 | [+0.039, +0.285] | 0.0324 |
| NAS100@H1 | 71 | 71 | +0.153 | [+0.048, +0.258] | 0.0175 |
| NZDUSD@H1 | 28 | 28 | -0.119 | [-0.330, +0.093] | 0.3478 |
| UK100@H1 | 41 | 41 | +0.151 | [+0.009, +0.293] | 0.0808 |
| US500@H1 | 61 | 61 | +0.075 | [-0.053, +0.203] | 0.3302 |
| USDCAD@H1 | 25 | 25 | -0.182 | [-0.406, +0.042] | 0.1772 |
| USDCHF@H1 | 37 | 37 | +0.060 | [-0.107, +0.227] | 0.5455 |
| USDJPY@H1 | 40 | 40 | +0.022 | [-0.141, +0.185] | 0.8199 |
| XAGUSD@H1 | 46 | 46 | +0.094 | [-0.048, +0.236] | 0.2730 |
| XAUUSD@H1 | 59 | 59 | +0.149 | [+0.034, +0.264] | 0.0338 |
| XTIUSD@H1 | 24 | 24 | +0.104 | [-0.106, +0.315] | 0.4044 |

Target before stop: 58% of events vs 51% baseline (excess +0.069, 90% CI [+0.018, +0.121]).
FDR: p 0.0931, BH q 0.4090 over 589 tests (every formation ever tested, the untested at p = 1).
Detected on 674 bars of 1145574; 674 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 0.5 ATR, closed at the horizon), after costs: 635 trades, E +0.019R, 90% CI [-0.045, +0.082], PF 1.08, total +12.0R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@H1 | 68 | +7.9 | 1.679 | 0 | ok |
| US500@H1 | 59 | +2.2 | 1.177 | 0 | ok |
| GER40@H1 | 59 | +1.5 | 1.114 | 1 | ok |
| UK100@H1 | 38 | +1.9 | 1.228 | 0 | ok |
| JP225@H1 | 50 | +1.1 | 1.093 | 0 | ok |
| XAUUSD@H1 | 55 | +8.3 | 1.938 | 0 | ok |
| XAGUSD@H1 | 41 | +2.7 | 1.325 | 0 | ok |
| XTIUSD@H1 | 25 | +2.0 | 1.357 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| EURUSD@H1 | 52 | -3.0 | 0.807 | 0 | ok |
| GBPUSD@H1 | 39 | -2.0 | 0.832 | 0 | ok |
| USDJPY@H1 | 34 | -1.6 | 0.851 | 0 | ok |
| AUDUSD@H1 | 30 | -1.9 | 0.78 | 0 | ok |
| USDCAD@H1 | 25 | -6.8 | 0.399 | 0 | ok |
| USDCHF@H1 | 36 | +2.3 | 1.277 | 0 | ok |
| NZDUSD@H1 | 24 | -2.8 | 0.665 | 0 | ok |

_Run time 229 s._
