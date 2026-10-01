# nas100_last_half_hour_momentum · REJECTED

NAS100 first half hour predicts the last half hour (timing). Claim: with the detected side, 0.3 ATR within 30m, in 55% of cases.
Tracks: NAS100 × M5, M15, M30. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.04 ATR, 95% CI top +0.01 < 0.1

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour in the year). Day-clustered errors.

| group | events | days | excess ATR | 95% CI | p |
|---|---|---|---|---|---|
| **all** | 6691 | 2346 | -0.044 | [-0.102, +0.013] | 0.1308 |
| high | 2117 | 868 | -0.019 | [-0.114, +0.076] | 0.6948 |
| low | 2321 | 951 | +0.014 | [-0.083, +0.111] | 0.7816 |
| mid | 2253 | 1051 | -0.128 | [-0.219, -0.037] | 0.0058 |
| long | 3767 | 1316 | -0.027 | [-0.104, +0.050] | 0.4960 |
| short | 2924 | 1031 | -0.067 | [-0.153, +0.020] | 0.1291 |
| 1st half | 3344 | 1171 | +0.013 | [-0.071, +0.097] | 0.7568 |
| 2nd half | 3347 | 1175 | -0.102 | [-0.180, -0.023] | 0.0110 |
| NAS100@M15 | 2225 | 2225 | -0.038 | [-0.087, +0.011] | 0.1252 |
| NAS100@M30 | 2122 | 2122 | -0.031 | [-0.068, +0.007] | 0.1144 |
| NAS100@M5 | 2344 | 2344 | -0.063 | [-0.149, +0.023] | 0.1523 |

Reached 0.3 ATR: 76% of events vs 76% baseline (excess +0.004, 95% CI [-0.012, +0.020]); claimed 55%.
FDR: p 0.1308, BH q 0.5521 over 47 tests (every formation ever tested, the untested at p = 1).
Detected on 6691 bars of 1118563; 6691 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 17 s._
