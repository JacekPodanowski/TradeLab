# open_drive_continuation · REJECTED

Open-drive continuation (Market Profile) (continuation). Claim: with the detected side, 1.0 ATR within 40 bars.
Tracks: US500, NAS100 × M5. Tested 2026-10-14, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.05 R, 90% CI top +0.09 < 0.1; as a trade -0.19R after costs on 2644

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2673 | 1724 | +0.049 | [+0.011, +0.087] | 0.0342 |
| high | 656 | 451 | +0.098 | [+0.021, +0.174] | 0.0362 |
| low | 1283 | 917 | +0.035 | [-0.017, +0.087] | 0.2734 |
| mid | 734 | 571 | +0.030 | [-0.039, +0.099] | 0.4696 |
| long | 1542 | 1002 | +0.066 | [+0.016, +0.116] | 0.0287 |
| short | 1131 | 735 | +0.025 | [-0.034, +0.084] | 0.4800 |
| 1st half | 1336 | 876 | +0.021 | [-0.032, +0.074] | 0.5165 |
| 2nd half | 1337 | 848 | +0.077 | [+0.022, +0.132] | 0.0208 |
| NAS100@M5 | 1355 | 1355 | +0.085 | [+0.040, +0.129] | 0.0018 |
| US500@M5 | 1318 | 1318 | +0.012 | [-0.033, +0.058] | 0.6576 |

Target before stop: 53% of events vs 50% baseline (excess +0.024, 90% CI [+0.005, +0.043]).
FDR: p 0.0342, BH q 0.2642 over 540 tests (every formation ever tested, the untested at p = 1).
Detected on 2673 bars of 1543595; 2673 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 2644 trades, E -0.185R, 90% CI [-0.220, -0.150], PF 0.65, total -489.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| US500@M5 | 1293 | -361.0 | 0.51 | 25 | ok |
| NAS100@M5 | 1351 | -128.2 | 0.811 | 4 | ok |

_Run time 23 s._
