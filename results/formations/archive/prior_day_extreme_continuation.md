# prior_day_extreme_continuation · REJECTED

Prior-day-extreme continuation (breakout). Claim: with the detected side, 0.5 ATR within 20 bars.
Tracks: BTCUSD, XAUUSD, NAS100, EURUSD × M15, H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.02 < 0.1; as a trade -0.18R after costs on 32627

**Claim warning:** random bars reach the 0.5-ATR target first 66% of the time (> 60%): a wider target makes it a real claim.

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 19518 | 2577 | +0.007 | [-0.002, +0.017] | 0.2012 |
| high | 7540 | 2049 | +0.007 | [-0.007, +0.022] | 0.3923 |
| low | 6111 | 1836 | +0.008 | [-0.008, +0.025] | 0.4021 |
| mid | 5867 | 2103 | +0.006 | [-0.010, +0.022] | 0.5606 |
| long | 10418 | 2259 | +0.010 | [-0.003, +0.022] | 0.2157 |
| short | 9100 | 2093 | +0.005 | [-0.009, +0.018] | 0.5814 |
| 1st half | 9759 | 1329 | +0.010 | [-0.003, +0.023] | 0.2115 |
| 2nd half | 9759 | 1249 | +0.004 | [-0.009, +0.017] | 0.5813 |
| BTCUSD@H1 | 1617 | 1457 | +0.076 | [+0.049, +0.104] | 0.0000 |
| BTCUSD@M15 | 2879 | 1725 | +0.025 | [+0.002, +0.048] | 0.0697 |
| EURUSD@H1 | 1826 | 1715 | +0.000 | [-0.028, +0.028] | 0.9926 |
| EURUSD@M15 | 3263 | 2087 | -0.029 | [-0.050, -0.008] | 0.0210 |
| NAS100@H1 | 1848 | 1705 | +0.014 | [-0.013, +0.041] | 0.3886 |
| NAS100@M15 | 3317 | 2081 | +0.010 | [-0.010, +0.031] | 0.4106 |
| XAUUSD@H1 | 1717 | 1613 | +0.003 | [-0.025, +0.031] | 0.8489 |
| XAUUSD@M15 | 3051 | 2003 | -0.009 | [-0.030, +0.013] | 0.4983 |

Target before stop: 67% of events vs 66% baseline (excess +0.005, 90% CI [-0.001, +0.011]).
FDR: p 0.2012, BH q 0.6499 over 521 tests (every formation ever tested, the untested at p = 1).
Detected on 34951 bars of 1294886; 19518 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 0.5 ATR, closed at the horizon), after costs: 32627 trades, E -0.177R, 90% CI [-0.186, -0.169], PF 0.56, total -5790.6R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| BTCUSD@M15 | 4566 | -1341.2 | 0.385 | 243 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H1 | 2594 | -386.7 | 0.616 | 46 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| XAUUSD@M15 | 5057 | -875.8 | 0.57 | 2 | ok |
| XAUUSD@H1 | 2909 | -238.8 | 0.772 | 5 | ok |
| NAS100@M15 | 5587 | -1195.3 | 0.487 | 57 | ok |
| NAS100@H1 | 3159 | -366.3 | 0.689 | 12 | ok |
| EURUSD@M15 | 5583 | -1079.7 | 0.538 | 9 | ok |
| EURUSD@H1 | 3172 | -306.8 | 0.743 | 7 | ok |

_Run time 54 s._
