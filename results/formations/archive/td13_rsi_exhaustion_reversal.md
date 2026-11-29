# td13_rsi_exhaustion_reversal · REJECTED

TD Sequential 13 exhaustion reversal (RSI-filtered) (reversal). Claim: with the detected side, 1.0 ATR within 50 bars.
Tracks: EURUSD, GBPUSD, USDJPY, USDCHF, AUDUSD, USDCAD × H1. Tested 2026-11-08, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.02 R, 90% CI top +0.06 < 0.1; as a trade -0.10R after costs on 1740

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1594 | 1160 | +0.022 | [-0.020, +0.065] | 0.3900 |
| high | 552 | 442 | +0.030 | [-0.041, +0.102] | 0.4834 |
| low | 598 | 502 | +0.047 | [-0.024, +0.117] | 0.2784 |
| mid | 444 | 394 | -0.021 | [-0.101, +0.060] | 0.6720 |
| long | 738 | 644 | +0.021 | [-0.042, +0.084] | 0.5845 |
| short | 856 | 740 | +0.023 | [-0.034, +0.081] | 0.5025 |
| 1st half | 797 | 583 | +0.002 | [-0.057, +0.061] | 0.9587 |
| 2nd half | 797 | 578 | +0.043 | [-0.019, +0.104] | 0.2528 |
| AUDUSD@H1 | 251 | 251 | +0.086 | [-0.018, +0.191] | 0.1746 |
| EURUSD@H1 | 248 | 248 | +0.008 | [-0.097, +0.113] | 0.9006 |
| GBPUSD@H1 | 272 | 272 | +0.069 | [-0.032, +0.169] | 0.2610 |
| USDCAD@H1 | 272 | 272 | +0.029 | [-0.071, +0.129] | 0.6351 |
| USDCHF@H1 | 268 | 268 | +0.013 | [-0.088, +0.114] | 0.8367 |
| USDJPY@H1 | 283 | 283 | -0.064 | [-0.163, +0.035] | 0.2869 |

Target before stop: 51% of events vs 50% baseline (excess +0.010, 90% CI [-0.011, +0.031]).
FDR: p 0.3900, BH q 0.7757 over 658 tests (every formation ever tested, the untested at p = 1).
Detected on 1741 bars of 413878; 1594 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 1740 trades, E -0.100R, 90% CI [-0.140, -0.059], PF 0.82, total -173.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| EURUSD@H1 | 267 | -28.4 | 0.807 | 1 | ok |
| GBPUSD@H1 | 298 | -5.3 | 0.964 | 0 | ok |
| USDJPY@H1 | 310 | -60.3 | 0.675 | 0 | ok |
| USDCHF@H1 | 291 | -44.4 | 0.732 | 1 | ok |
| AUDUSD@H1 | 273 | -2.4 | 0.983 | 0 | ok |
| USDCAD@H1 | 301 | -32.9 | 0.799 | 1 | ok |

_Run time 34 s._
