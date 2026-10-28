# liquidity_grab_fvg_mss · REJECTED

Liquidity Grab with FVG and MSS (reversal). Claim: with the detected side, 1.0 ATR within 20 bars.
Tracks: XAUUSD, NAS100, EURUSD × M15, H1. Tested 2026-10-28, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.01 R, 90% CI top -0.00 < 0.1; as a trade -0.20R after costs on 41250

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 32126 | 2600 | -0.011 | [-0.021, -0.002] | 0.0530 |
| high | 10723 | 2129 | -0.002 | [-0.019, +0.014] | 0.8091 |
| low | 11623 | 2141 | -0.015 | [-0.031, +0.001] | 0.1166 |
| mid | 9780 | 2373 | -0.017 | [-0.034, +0.000] | 0.1034 |
| long | 16706 | 2594 | -0.004 | [-0.018, +0.009] | 0.6216 |
| short | 15420 | 2592 | -0.019 | [-0.034, -0.005] | 0.0249 |
| 1st half | 16063 | 1305 | -0.004 | [-0.017, +0.010] | 0.6551 |
| 2nd half | 16063 | 1296 | -0.019 | [-0.033, -0.005] | 0.0234 |
| EURUSD@H1 | 2234 | 1902 | -0.010 | [-0.045, +0.025] | 0.6413 |
| EURUSD@M15 | 8796 | 2596 | -0.036 | [-0.054, -0.019] | 0.0008 |
| NAS100@H1 | 2155 | 1829 | +0.008 | [-0.027, +0.044] | 0.6988 |
| NAS100@M15 | 8438 | 2581 | +0.014 | [-0.004, +0.033] | 0.1925 |
| XAUUSD@H1 | 2070 | 1795 | +0.011 | [-0.025, +0.047] | 0.6275 |
| XAUUSD@M15 | 8433 | 2581 | -0.022 | [-0.041, -0.004] | 0.0449 |

Target before stop: 49% of events vs 49% baseline (excess -0.003, 90% CI [-0.008, +0.002]).
FDR: p 0.0530, BH q 0.3090 over 612 tests (every formation ever tested, the untested at p = 1).
Detected on 42148 bars of 997596; 32126 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 41250 trades, E -0.200R, 90% CI [-0.209, -0.192], PF 0.65, total -8256.1R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M15 | 10961 | -2219.7 | 0.653 | 18 | ok |
| XAUUSD@H1 | 2702 | -194.7 | 0.862 | 3 | ok |
| NAS100@M15 | 10660 | -2455.5 | 0.592 | 226 | ok |
| NAS100@H1 | 2803 | -285.8 | 0.805 | 6 | ok |
| EURUSD@M15 | 11267 | -2778.1 | 0.604 | 30 | ok |
| EURUSD@H1 | 2857 | -322.3 | 0.797 | 3 | ok |

_Run time 53 s._
