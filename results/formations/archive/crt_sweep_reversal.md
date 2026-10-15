# crt_sweep_reversal · REJECTED

CRT one-sided sweep reversal (reversal). Claim: with the detected side, 0.8 ATR within 1 bars.
Tracks: EURUSD, GBPUSD, XAUUSD × M15, H1. Tested 2026-10-15, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.00 R, 90% CI top +0.00 < 0.1; as a trade -0.17R after costs on 136912

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.8 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 131071 | 2603 | +0.001 | [-0.002, +0.004] | 0.5107 |
| high | 39971 | 2298 | +0.001 | [-0.004, +0.006] | 0.7225 |
| low | 51403 | 2334 | +0.003 | [-0.001, +0.008] | 0.2092 |
| mid | 39697 | 2487 | -0.002 | [-0.007, +0.003] | 0.5534 |
| long | 65053 | 2600 | +0.001 | [-0.004, +0.005] | 0.8048 |
| short | 66018 | 2601 | +0.002 | [-0.002, +0.006] | 0.5258 |
| 1st half | 65534 | 1289 | +0.003 | [-0.001, +0.007] | 0.1862 |
| 2nd half | 65537 | 1315 | -0.001 | [-0.005, +0.003] | 0.6928 |
| EURUSD@H1 | 8995 | 2546 | -0.003 | [-0.013, +0.007] | 0.6036 |
| EURUSD@M15 | 34924 | 2597 | +0.005 | [-0.000, +0.010] | 0.1057 |
| GBPUSD@H1 | 8873 | 2529 | -0.001 | [-0.011, +0.009] | 0.8240 |
| GBPUSD@M15 | 35080 | 2600 | -0.000 | [-0.006, +0.005] | 0.8773 |
| XAUUSD@H1 | 8620 | 2512 | -0.005 | [-0.015, +0.005] | 0.3892 |
| XAUUSD@M15 | 34579 | 2585 | +0.002 | [-0.003, +0.007] | 0.5408 |

Target before stop: 19% of events vs 19% baseline (excess -0.002, 90% CI [-0.004, -0.000]).
FDR: p 0.5107, BH q 0.9287 over 551 tests (every formation ever tested, the untested at p = 1).
Detected on 137197 bars of 1017060; 131071 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 0.8 ATR, closed at the horizon), after costs: 136912 trades, E -0.166R, 90% CI [-0.169, -0.163], PF 0.50, total -22667.5R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| EURUSD@M15 | 36419 | -6910.4 | 0.456 | 80 | ok |
| EURUSD@H1 | 9397 | -895.5 | 0.668 | 19 | ok |
| GBPUSD@M15 | 36647 | -6708.3 | 0.466 | 119 | ok |
| GBPUSD@H1 | 9274 | -763.4 | 0.703 | 29 | ok |
| XAUUSD@M15 | 36153 | -6501.6 | 0.459 | 66 | ok |
| XAUUSD@H1 | 9022 | -888.3 | 0.649 | 14 | ok |

_Run time 70 s._
