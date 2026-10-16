# pgo_breakout · NEEDS_MORE_DATA

Pretty Good Oscillator breakout (breakout). Claim: with the detected side, 1.0 ATR within 50 bars.
Tracks: XAUUSD, NAS100, EURUSD, USDJPY, BTCUSD × H4. Tested 2026-10-16, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: edge +0.14 R (q 0.029), +0.00R/trade, CI spans 0

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 598 | 507 | +0.136 | [+0.066, +0.205] | 0.0014 |
| high | 241 | 222 | +0.129 | [+0.022, +0.235] | 0.0478 |
| low | 177 | 164 | +0.084 | [-0.045, +0.212] | 0.2825 |
| mid | 180 | 169 | +0.197 | [+0.076, +0.317] | 0.0075 |
| long | 315 | 291 | +0.112 | [+0.020, +0.203] | 0.0455 |
| short | 283 | 256 | +0.163 | [+0.063, +0.263] | 0.0078 |
| 1st half | 299 | 254 | +0.204 | [+0.105, +0.304] | 0.0008 |
| 2nd half | 299 | 254 | +0.067 | [-0.030, +0.165] | 0.2535 |
| BTCUSD@H4 | 139 | 139 | +0.224 | [+0.087, +0.362] | 0.0079 |
| EURUSD@H4 | 99 | 99 | +0.142 | [-0.023, +0.307] | 0.1572 |
| NAS100@H4 | 134 | 134 | +0.115 | [-0.027, +0.257] | 0.1815 |
| USDJPY@H4 | 122 | 122 | +0.066 | [-0.085, +0.217] | 0.4713 |
| XAUUSD@H4 | 104 | 104 | +0.121 | [-0.040, +0.281] | 0.2156 |

Target before stop: 56% of events vs 50% baseline (excess +0.065, 90% CI [+0.030, +0.100]).
FDR: p 0.0014, BH q 0.0288 over 564 tests (every formation ever tested, the untested at p = 1).
Detected on 897 bars of 84032; 598 events after the no-overlap rule.

## Mini-backtest

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 1002 trades, E +0.003R, 90% CI [-0.050, +0.056], PF 1.01, total +3.0R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H4 | 192 | -5.6 | 0.941 | 1 | ok |
| NAS100@H4 | 228 | -18.4 | 0.844 | 0 | ok |
| EURUSD@H4 | 168 | +5.0 | 1.062 | 1 | ok |
| USDJPY@H4 | 201 | +10.0 | 1.107 | 0 | ok |
| BTCUSD@H4 | 213 | +12.1 | 1.128 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |

_Run time 14 s._
