# session_close_location_continuation · REJECTED

Session close-location continuation (continuation). Claim: with the detected side, 1.0 ATR within 20 bars.
Tracks: NAS100, US500 × M15, M30. Tested 2026-11-04, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.00 R, 90% CI top +0.03 < 0.1; as a trade -0.36R after costs on 9850

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 9898 | 2482 | +0.002 | [-0.028, +0.032] | 0.9140 |
| high | 3570 | 1087 | -0.008 | [-0.055, +0.039] | 0.7697 |
| low | 3448 | 1057 | -0.027 | [-0.076, +0.023] | 0.3724 |
| mid | 2880 | 1087 | +0.049 | [-0.000, +0.099] | 0.1024 |
| long | 5758 | 1585 | +0.019 | [-0.020, +0.058] | 0.4205 |
| short | 4140 | 1180 | -0.022 | [-0.070, +0.026] | 0.4485 |
| 1st half | 4948 | 1244 | +0.013 | [-0.030, +0.055] | 0.6272 |
| 2nd half | 4950 | 1238 | -0.009 | [-0.050, +0.032] | 0.7266 |
| NAS100@M15 | 2482 | 2482 | +0.023 | [-0.011, +0.058] | 0.2662 |
| NAS100@M30 | 2482 | 2482 | +0.051 | [+0.018, +0.084] | 0.0108 |
| US500@M15 | 2467 | 2467 | -0.045 | [-0.081, -0.009] | 0.0375 |
| US500@M30 | 2467 | 2467 | -0.022 | [-0.056, +0.012] | 0.2893 |

Target before stop: 43% of events vs 43% baseline (excess +0.003, 90% CI [-0.011, +0.017]).
FDR: p 0.9140, BH q 1.0000 over 640 tests (every formation ever tested, the untested at p = 1).
Detected on 9898 bars of 780184; 9898 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 9850 trades, E -0.357R, 90% CI [-0.384, -0.330], PF 0.43, total -3520.7R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M15 | 2471 | -775.3 | 0.488 | 12 | ok |
| NAS100@M30 | 2478 | -577.3 | 0.585 | 5 | ok |
| US500@M15 | 2444 | -1184.7 | 0.308 | 24 | ok |
| US500@M30 | 2457 | -983.5 | 0.384 | 11 | ok |

_Run time 31 s._
