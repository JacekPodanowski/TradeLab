# xagusd_three_low_macd_reversal · REJECTED

XAGUSD 1H three-lower-low MACD exhaustion reversal (reversal). Claim: with the detected side, 0.5 ATR within 2 bars.
Tracks: XAGUSD × H1. Tested 2026-10-10, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.03 < 0.1; as a trade -0.40R after costs on 5463

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 4170 | 2146 | +0.013 | [-0.003, +0.029] | 0.1908 |
| high | 1479 | 913 | +0.017 | [-0.010, +0.045] | 0.2960 |
| low | 1487 | 902 | -0.007 | [-0.034, +0.020] | 0.6772 |
| mid | 1204 | 865 | +0.031 | [+0.002, +0.061] | 0.0826 |
| long | 1953 | 1296 | +0.019 | [-0.004, +0.043] | 0.1781 |
| short | 2217 | 1404 | +0.007 | [-0.015, +0.029] | 0.5968 |
| 1st half | 2085 | 1103 | +0.009 | [-0.014, +0.032] | 0.5030 |
| 2nd half | 2085 | 1044 | +0.016 | [-0.006, +0.039] | 0.2380 |
| XAGUSD@H1 | 4170 | 2146 | +0.013 | [-0.003, +0.029] | 0.1908 |

Target before stop: 55% of events vs 52% baseline (excess +0.036, 90% CI [+0.024, +0.049]).
FDR: p 0.1908, BH q 0.4827 over 210 tests (every formation ever tested, the untested at p = 1).
Detected on 5939 bars of 65500; 4170 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 0.5 ATR, closed at the horizon), after costs: 5463 trades, E -0.401R, 90% CI [-0.417, -0.384], PF 0.21, total -2189.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAGUSD@H1 | 5463 | -2189.8 | 0.213 | 14 | ok |

_Run time 7 s._
