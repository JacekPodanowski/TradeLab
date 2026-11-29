# btc_12h_session_reversal · REJECTED

Bitcoin 12-hour same-session reversal (reversal). Claim: with the detected side, 1.0 ATR within 12 bars.
Tracks: BTCUSD × H1. Tested 2026-11-09, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.04 R, 90% CI top -0.00 < 0.1; as a trade -0.28R after costs on 4527

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 3009 | 2282 | -0.037 | [-0.073, -0.000] | 0.0968 |
| high | 1114 | 890 | -0.062 | [-0.113, -0.010] | 0.0497 |
| low | 1084 | 873 | -0.022 | [-0.094, +0.050] | 0.6157 |
| mid | 811 | 701 | -0.022 | [-0.084, +0.039] | 0.5531 |
| long | 1482 | 1482 | -0.019 | [-0.074, +0.035] | 0.5626 |
| short | 1527 | 1527 | -0.054 | [-0.102, -0.006] | 0.0660 |
| 1st half | 1504 | 1150 | -0.075 | [-0.133, -0.016] | 0.0356 |
| 2nd half | 1505 | 1133 | +0.001 | [-0.042, +0.044] | 0.9678 |
| BTCUSD@H1 | 3009 | 2282 | -0.037 | [-0.073, -0.000] | 0.0968 |

Target before stop: 47% of events vs 48% baseline (excess -0.010, 90% CI [-0.025, +0.005]).
FDR: p 0.0968, BH q 0.4118 over 662 tests (every formation ever tested, the untested at p = 1).
Detected on 4552 bars of 60277; 3009 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 4527 trades, E -0.279R, 90% CI [-0.306, -0.251], PF 0.56, total -1262.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| BTCUSD@H1 | 4527 | -1262.3 | 0.558 | 63 | 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06) |

_Run time 7 s._
