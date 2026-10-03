# nas100_orb_breakout · REJECTED

NY opening-range breakout (5/15/30 min) (breakout). Claim: with the detected side, 1.0 ATR within 5h, in 55% of cases.
Tracks: NAS100 × M5. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: edge +0.44 ATR (q 0.075) doesn't pay: -0.14R after costs

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only). Day-clustered errors.

| group | events | days | excess ATR | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2565 | 2565 | +0.442 | [+0.153, +0.731] | 0.0118 |
| high | 909 | 909 | +0.295 | [-0.133, +0.722] | 0.2567 |
| low | 633 | 633 | +0.101 | [-0.523, +0.726] | 0.7893 |
| mid | 1023 | 1023 | +0.784 | [+0.302, +1.265] | 0.0073 |
| long | 1350 | 1350 | +0.386 | [+0.002, +0.771] | 0.0984 |
| short | 1215 | 1215 | +0.504 | [+0.069, +0.939] | 0.0568 |
| 1st half | 1282 | 1282 | +0.751 | [+0.325, +1.177] | 0.0037 |
| 2nd half | 1283 | 1283 | +0.133 | [-0.257, +0.523] | 0.5749 |
| NAS100@M5 | 2565 | 2565 | +0.442 | [+0.153, +0.731] | 0.0118 |

Reached 1.0 ATR: 90% of events vs 89% baseline (excess +0.013, 90% CI [+0.004, +0.023]); claimed 55%.
FDR: p 0.0118, BH q 0.0754 over 68 tests (every formation ever tested, the untested at p = 1).
Detected on 2565 bars of 744823; 2565 events after the no-overlap rule.

## Mini-backtest

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 2564 trades, E -0.144R, 90% CI [-0.174, -0.115], PF 0.72, total -370.2R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M5 | 2564 | -370.2 | 0.722 | 2 | ok |

_Run time 77 s._
