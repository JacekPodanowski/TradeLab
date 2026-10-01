# double_bottom_top · NEEDS_MORE_DATA

Double bottom / double top with a neckline break (reversal). Claim: with the detected side, 1.5 ATR within 20 bars.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD × H1, H4. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.13 ATR, q 0.231

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour in the year). Day-clustered errors.

| group | events | days | excess ATR | 95% CI | p |
|---|---|---|---|---|---|
| **all** | 4407 | 2124 | +0.126 | [+0.019, +0.233] | 0.0207 |
| high | 1542 | 1069 | +0.029 | [-0.125, +0.182] | 0.7146 |
| low | 1375 | 990 | +0.245 | [+0.034, +0.456] | 0.0228 |
| mid | 1490 | 1120 | +0.118 | [-0.056, +0.292] | 0.1849 |
| long | 2259 | 1475 | +0.035 | [-0.115, +0.185] | 0.6450 |
| short | 2148 | 1424 | +0.222 | [+0.075, +0.369] | 0.0031 |
| 1st half | 2203 | 1124 | +0.183 | [+0.036, +0.330] | 0.0149 |
| 2nd half | 2204 | 1000 | +0.070 | [-0.086, +0.225] | 0.3793 |
| BTCUSD@H1 | 424 | 420 | +0.374 | [-0.014, +0.763] | 0.0587 |
| BTCUSD@H4 | 111 | 111 | +0.122 | [-0.460, +0.703] | 0.6796 |
| EURUSD@H1 | 556 | 546 | +0.092 | [-0.161, +0.344] | 0.4758 |
| EURUSD@H4 | 149 | 148 | +0.389 | [-0.134, +0.912] | 0.1436 |
| GBPUSD@H1 | 569 | 562 | +0.015 | [-0.240, +0.270] | 0.9065 |
| GBPUSD@H4 | 139 | 139 | -0.109 | [-0.576, +0.358] | 0.6443 |
| NAS100@H1 | 487 | 471 | +0.012 | [-0.290, +0.314] | 0.9388 |
| NAS100@H4 | 162 | 162 | -0.190 | [-0.736, +0.356] | 0.4934 |
| USDJPY@H1 | 509 | 501 | +0.127 | [-0.216, +0.469] | 0.4678 |
| USDJPY@H4 | 135 | 135 | +0.109 | [-0.470, +0.688] | 0.7092 |
| XAUUSD@H1 | 476 | 473 | +0.120 | [-0.205, +0.446] | 0.4675 |
| XAUUSD@H4 | 142 | 142 | -0.148 | [-0.700, +0.403] | 0.5959 |
| XTIUSD@H1 | 415 | 409 | +0.435 | [+0.137, +0.732] | 0.0043 |
| XTIUSD@H4 | 133 | 133 | +0.082 | [-0.477, +0.640] | 0.7729 |

Reached 1.5 ATR: 61% of events vs 59% baseline (excess +0.017, 95% CI [+0.003, +0.032]).
FDR: p 0.0207, BH q 0.2311 over 43 tests (every formation ever tested, the untested at p = 1).
Detected on 5081 bars of 536529; 4407 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 55 s._
