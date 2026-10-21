# eod_losers_only_bounce · REJECTED

Losers-only end-of-day bounce (reversal). Claim: with the detected side, 0.5 ATR within 6 bars.
Tracks: NAS100, US500 × M5. Tested 2026-10-21, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.00 R, 90% CI top +0.03 < 0.1; as a trade -0.18R after costs on 2227

**Claim warning:** random bars reach the 0.5-ATR target first 66% of the time (> 60%): a wider target makes it a real claim.

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2230 | 1299 | +0.003 | [-0.029, +0.034] | 0.8831 |
| high | 1008 | 603 | -0.001 | [-0.049, +0.046] | 0.9605 |
| low | 530 | 372 | +0.020 | [-0.040, +0.080] | 0.5776 |
| mid | 692 | 486 | -0.004 | [-0.058, +0.049] | 0.8923 |
| long | 2230 | 1299 | +0.003 | [-0.029, +0.034] | 0.8831 |
| 1st half | 1114 | 668 | +0.031 | [-0.012, +0.073] | 0.2384 |
| 2nd half | 1116 | 631 | -0.025 | [-0.071, +0.021] | 0.3703 |
| NAS100@M5 | 1109 | 1109 | +0.002 | [-0.033, +0.037] | 0.9180 |
| US500@M5 | 1121 | 1121 | +0.003 | [-0.031, +0.038] | 0.8715 |

Target before stop: 66% of events vs 66% baseline (excess +0.006, 90% CI [-0.015, +0.027]).
FDR: p 0.8831, BH q 1.0000 over 595 tests (every formation ever tested, the untested at p = 1).
Detected on 2230 bars of 1543595; 2230 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 0.5 ATR, closed at the horizon), after costs: 2227 trades, E -0.177R, 90% CI [-0.206, -0.149], PF 0.51, total -395.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M5 | 1108 | -142.6 | 0.623 | 1 | ok |
| US500@M5 | 1119 | -252.6 | 0.4 | 2 | ok |

_Run time 26 s._
