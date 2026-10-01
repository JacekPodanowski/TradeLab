# double_bottom_top · NEEDS_MORE_DATA

Double bottom / double top with a neckline break (reversal). Claim: with the detected side, 1.5 ATR within 20 bars.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD × H1, H4. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.13 ATR, q 0.109

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only). Day-clustered errors.

| group | events | days | excess ATR | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 4273 | 2098 | +0.130 | [+0.039, +0.221] | 0.0193 |
| high | 1453 | 1020 | +0.108 | [-0.033, +0.249] | 0.2078 |
| low | 1510 | 1058 | +0.143 | [-0.023, +0.308] | 0.1562 |
| mid | 1310 | 1000 | +0.140 | [-0.015, +0.295] | 0.1369 |
| long | 2183 | 1442 | +0.034 | [-0.094, +0.162] | 0.6587 |
| short | 2090 | 1398 | +0.230 | [+0.104, +0.356] | 0.0027 |
| 1st half | 2135 | 1109 | +0.176 | [+0.050, +0.302] | 0.0218 |
| 2nd half | 2138 | 989 | +0.084 | [-0.048, +0.217] | 0.2952 |
| BTCUSD@H1 | 418 | 414 | +0.430 | [+0.099, +0.760] | 0.0327 |
| BTCUSD@H4 | 111 | 111 | +0.231 | [-0.247, +0.710] | 0.4239 |
| EURUSD@H1 | 556 | 546 | +0.109 | [-0.102, +0.320] | 0.3950 |
| EURUSD@H4 | 134 | 133 | +0.289 | [-0.180, +0.758] | 0.3099 |
| GBPUSD@H1 | 569 | 562 | +0.026 | [-0.188, +0.240] | 0.8433 |
| GBPUSD@H4 | 117 | 117 | -0.121 | [-0.564, +0.323] | 0.6530 |
| NAS100@H1 | 484 | 468 | +0.014 | [-0.240, +0.269] | 0.9272 |
| NAS100@H4 | 136 | 136 | -0.397 | [-0.900, +0.106] | 0.1933 |
| USDJPY@H1 | 509 | 501 | +0.152 | [-0.136, +0.439] | 0.3846 |
| USDJPY@H4 | 115 | 115 | +0.159 | [-0.368, +0.685] | 0.6185 |
| XAUUSD@H1 | 474 | 471 | +0.113 | [-0.158, +0.385] | 0.4925 |
| XAUUSD@H4 | 121 | 121 | -0.151 | [-0.664, +0.362] | 0.6271 |
| XTIUSD@H1 | 410 | 404 | +0.422 | [+0.170, +0.674] | 0.0060 |
| XTIUSD@H4 | 119 | 119 | -0.053 | [-0.534, +0.428] | 0.8557 |

Reached 1.5 ATR: 61% of events vs 59% baseline (excess +0.018, 90% CI [+0.005, +0.030]).
FDR: p 0.0193, BH q 0.1094 over 56 tests (every formation ever tested, the untested at p = 1).
Detected on 4918 bars of 536529; 4273 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 96 s._
