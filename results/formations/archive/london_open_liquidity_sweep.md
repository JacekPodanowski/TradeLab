# london_open_liquidity_sweep · REJECTED

London Open Liquidity Sweep & Reversal (reversal). Claim: with the detected side, 1.5 ATR within 20 bars.
Tracks: XAUUSD × M5, M15. Tested 2026-10-23, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.06 R, 90% CI top -0.02 < 0.1; as a trade -0.32R after costs on 5854

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 3661 | 1658 | -0.055 | [-0.094, -0.016] | 0.0199 |
| high | 1214 | 670 | -0.112 | [-0.177, -0.047] | 0.0046 |
| low | 1413 | 745 | -0.034 | [-0.095, +0.027] | 0.3554 |
| mid | 1034 | 669 | -0.017 | [-0.087, +0.053] | 0.6894 |
| long | 1781 | 865 | -0.045 | [-0.103, +0.012] | 0.1937 |
| short | 1880 | 924 | -0.064 | [-0.119, -0.010] | 0.0502 |
| 1st half | 1830 | 831 | -0.043 | [-0.097, +0.012] | 0.1976 |
| 2nd half | 1831 | 828 | -0.067 | [-0.123, -0.012] | 0.0462 |
| XAUUSD@M15 | 1678 | 1557 | -0.059 | [-0.107, -0.011] | 0.0447 |
| XAUUSD@M5 | 1983 | 1629 | -0.052 | [-0.096, -0.008] | 0.0543 |

Target before stop: 38% of events vs 40% baseline (excess -0.023, 90% CI [-0.038, -0.007]).
FDR: p 0.0199, BH q 0.1762 over 602 tests (every formation ever tested, the untested at p = 1).
Detected on 8913 bars of 1047268; 3661 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.5 ATR, closed at the horizon), after costs: 5854 trades, E -0.319R, 90% CI [-0.349, -0.288], PF 0.57, total -1865.9R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M5 | 3473 | -1282.7 | 0.515 | 3 | ok |
| XAUUSD@M15 | 2381 | -583.2 | 0.653 | 0 | ok |

_Run time 21 s._
