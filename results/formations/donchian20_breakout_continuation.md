# donchian20_breakout_continuation · REJECTED

20-bar Donchian breakout continuation (Turtle-style) (continuation). Claim: with the detected side, 1.5 ATR within 20 bars, in 40% of cases.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD × M30, H1. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.02 ATR, 95% CI top +0.07 < 0.1

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour in the year). Day-clustered errors.

| group | events | days | excess ATR | 95% CI | p |
|---|---|---|---|---|---|
| **all** | 45729 | 2604 | +0.021 | [-0.024, +0.067] | 0.3569 |
| high | 15396 | 2309 | -0.023 | [-0.088, +0.043] | 0.4997 |
| low | 14891 | 2283 | +0.124 | [+0.034, +0.214] | 0.0070 |
| mid | 15442 | 2490 | -0.034 | [-0.103, +0.035] | 0.3367 |
| long | 24106 | 2602 | +0.008 | [-0.064, +0.080] | 0.8240 |
| short | 21623 | 2593 | +0.036 | [-0.042, +0.114] | 0.3647 |
| 1st half | 22864 | 1363 | +0.025 | [-0.039, +0.088] | 0.4465 |
| 2nd half | 22865 | 1242 | +0.018 | [-0.047, +0.083] | 0.5866 |
| BTCUSD@H1 | 1877 | 1659 | +0.379 | [+0.195, +0.563] | 0.0001 |
| BTCUSD@M30 | 3723 | 2209 | +0.082 | [-0.051, +0.214] | 0.2271 |
| EURUSD@H1 | 2356 | 2074 | +0.018 | [-0.103, +0.140] | 0.7678 |
| EURUSD@M30 | 4679 | 2575 | -0.073 | [-0.172, +0.027] | 0.1510 |
| GBPUSD@H1 | 2405 | 2092 | -0.019 | [-0.143, +0.106] | 0.7684 |
| GBPUSD@M30 | 4649 | 2573 | -0.084 | [-0.188, +0.021] | 0.1159 |
| NAS100@H1 | 2306 | 2020 | +0.019 | [-0.121, +0.159] | 0.7883 |
| NAS100@M30 | 4575 | 2562 | -0.002 | [-0.120, +0.117] | 0.9769 |
| USDJPY@H1 | 2292 | 2020 | +0.092 | [-0.050, +0.234] | 0.2047 |
| USDJPY@M30 | 4541 | 2547 | +0.047 | [-0.055, +0.149] | 0.3666 |
| XAUUSD@H1 | 2168 | 1942 | +0.145 | [+0.008, +0.282] | 0.0382 |
| XAUUSD@M30 | 4349 | 2537 | +0.024 | [-0.079, +0.127] | 0.6470 |
| XTIUSD@H1 | 1981 | 1757 | -0.035 | [-0.180, +0.110] | 0.6382 |
| XTIUSD@M30 | 3828 | 2229 | -0.030 | [-0.150, +0.089] | 0.6178 |

Reached 1.5 ATR: 62% of events vs 61% baseline (excess +0.003, 95% CI [-0.002, +0.009]); claimed 40%.
FDR: p 0.3569, BH q 1.0000 over 42 tests (every formation ever tested, the untested at p = 1).
Detected on 91001 bars of 1281152; 45729 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 74 s._
