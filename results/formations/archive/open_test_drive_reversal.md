# open_test_drive_reversal · REJECTED

Open-test-drive reversal (Market Profile) (reversal). Claim: with the detected side, 1.0 ATR within 30 bars.
Tracks: US500, NAS100 × M5. Tested 2026-10-14, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.02 R, 90% CI top +0.04 < 0.1; as a trade -0.22R after costs on 7471

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 5550 | 1993 | +0.022 | [-0.002, +0.045] | 0.1259 |
| high | 2675 | 1170 | +0.040 | [+0.006, +0.074] | 0.0522 |
| low | 1233 | 644 | +0.035 | [-0.011, +0.080] | 0.2132 |
| mid | 1642 | 953 | -0.018 | [-0.060, +0.024] | 0.4795 |
| long | 2793 | 1786 | +0.009 | [-0.024, +0.043] | 0.6510 |
| short | 2757 | 1755 | +0.034 | [-0.000, +0.068] | 0.1029 |
| 1st half | 2775 | 993 | +0.018 | [-0.014, +0.051] | 0.3517 |
| 2nd half | 2775 | 1001 | +0.025 | [-0.008, +0.057] | 0.2186 |
| NAS100@M5 | 2715 | 1627 | +0.012 | [-0.018, +0.043] | 0.5026 |
| US500@M5 | 2835 | 1690 | +0.030 | [+0.000, +0.060] | 0.0971 |

Target before stop: 51% of events vs 50% baseline (excess +0.011, 90% CI [-0.001, +0.022]).
FDR: p 0.1259, BH q 0.5229 over 540 tests (every formation ever tested, the untested at p = 1).
Detected on 8508 bars of 1543595; 5550 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 7471 trades, E -0.223R, 90% CI [-0.243, -0.203], PF 0.61, total -1668.4R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| US500@M5 | 3854 | -1128.5 | 0.511 | 26 | ok |
| NAS100@M5 | 3617 | -539.9 | 0.726 | 5 | ok |

_Run time 22 s._
