# pgo_exact · NEEDS_MORE_DATA

Pretty Good Oscillator breakout (exact pgo) (breakout). Claim: with the detected side, 1.0 ATR within 50 bars.
Tracks: XAUUSD, NAS100, EURUSD, USDJPY, BTCUSD × H4. Tested 2026-10-25, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: edge +0.11 R (q 0.067), +0.00R/trade, CI spans 0

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 751 | 594 | +0.108 | [+0.045, +0.170] | 0.0047 |
| high | 302 | 268 | +0.111 | [+0.014, +0.208] | 0.0594 |
| low | 210 | 194 | +0.088 | [-0.027, +0.204] | 0.2058 |
| mid | 239 | 213 | +0.120 | [+0.012, +0.228] | 0.0676 |
| long | 376 | 346 | +0.112 | [+0.025, +0.199] | 0.0335 |
| short | 375 | 318 | +0.103 | [+0.013, +0.193] | 0.0591 |
| 1st half | 374 | 300 | +0.173 | [+0.083, +0.263] | 0.0018 |
| 2nd half | 377 | 294 | +0.043 | [-0.044, +0.129] | 0.4148 |
| BTCUSD@H4 | 169 | 169 | +0.240 | [+0.116, +0.365] | 0.0017 |
| EURUSD@H4 | 131 | 131 | +0.050 | [-0.094, +0.195] | 0.5642 |
| NAS100@H4 | 152 | 152 | +0.132 | [-0.001, +0.265] | 0.1029 |
| USDJPY@H4 | 156 | 155 | +0.117 | [-0.015, +0.249] | 0.1442 |
| XAUUSD@H4 | 143 | 142 | -0.033 | [-0.169, +0.103] | 0.6872 |

Target before stop: 55% of events vs 50% baseline (excess +0.051, 90% CI [+0.019, +0.082]).
FDR: p 0.0047, BH q 0.0674 over 608 tests (every formation ever tested, the untested at p = 1).
Detected on 1193 bars of 84032; 751 events after the no-overlap rule.

## Mini-backtest

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 1329 trades, E +0.001R, 90% CI [-0.045, +0.048], PF 1.00, total +1.9R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H4 | 256 | -22.9 | 0.832 | 1 | ok |
| NAS100@H4 | 278 | -3.2 | 0.976 | 0 | ok |
| EURUSD@H4 | 238 | +0.7 | 1.005 | 2 | ok |
| USDJPY@H4 | 278 | +15.0 | 1.116 | 0 | ok |
| BTCUSD@H4 | 279 | +12.4 | 1.099 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |

_Run time 19 s._
