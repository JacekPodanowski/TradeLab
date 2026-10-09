# session_open_fade · REJECTED

Session-open extension fades back to the session open (reversal). Claim: with the detected side, 1.0 ATR within 32 bars.
Tracks: XAUUSD, NAS100, GBPUSD, USDJPY × M15. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.01 R, 90% CI top +0.01 < 0.1; as a trade -0.13R after costs on 12616

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 7271 | 2453 | -0.008 | [-0.028, +0.011] | 0.4937 |
| high | 3913 | 1770 | -0.004 | [-0.031, +0.022] | 0.7903 |
| low | 1287 | 950 | -0.058 | [-0.103, -0.012] | 0.0371 |
| mid | 2071 | 1416 | +0.015 | [-0.021, +0.052] | 0.4843 |
| long | 3515 | 1919 | +0.001 | [-0.026, +0.029] | 0.9384 |
| short | 3756 | 2066 | -0.017 | [-0.044, +0.010] | 0.3081 |
| 1st half | 3635 | 1312 | -0.025 | [-0.052, +0.003] | 0.1425 |
| 2nd half | 3636 | 1142 | +0.008 | [-0.019, +0.036] | 0.6121 |
| GBPUSD@M15 | 1283 | 1190 | -0.005 | [-0.051, +0.042] | 0.8633 |
| NAS100@M15 | 2788 | 2126 | -0.031 | [-0.062, +0.001] | 0.1062 |
| USDJPY@M15 | 1009 | 936 | -0.048 | [-0.100, +0.004] | 0.1259 |
| XAUUSD@M15 | 2191 | 1881 | +0.037 | [+0.002, +0.072] | 0.0782 |

Target before stop: 49% of events vs 50% baseline (excess -0.003, 90% CI [-0.013, +0.006]).
FDR: p 0.4937, BH q 0.8312 over 203 tests (every formation ever tested, the untested at p = 1).
Detected on 14286 bars of 1072183; 7271 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 12616 trades, E -0.132R, 90% CI [-0.147, -0.117], PF 0.76, total -1663.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M15 | 3740 | -394.5 | 0.805 | 5 | ok |
| NAS100@M15 | 5081 | -716.6 | 0.745 | 5 | ok |
| GBPUSD@M15 | 2147 | -290.4 | 0.758 | 7 | ok |
| USDJPY@M15 | 1648 | -261.8 | 0.724 | 3 | ok |

_Run time 117 s._
