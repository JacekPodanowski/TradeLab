# tokyo_magic_candle_break_usdjpy · REJECTED

Tokyo bank-settlement magic-candle breakout (USDJPY) (breakout). Claim: with the detected side, 1.5 ATR within 60 bars.
Tracks: USDJPY × M1. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.02 R, 90% CI top +0.01 < 0.1; as a trade -0.97R after costs on 7653

**Claim warning:** horizon 60 bars is 60 bars of the M1 ATR on M1 (> 50): a higher timeframe, a daily ATR or a shorter horizon.

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 3326 | 1854 | -0.022 | [-0.057, +0.014] | 0.3133 |
| high | 902 | 627 | -0.041 | [-0.108, +0.027] | 0.3211 |
| low | 1333 | 876 | -0.039 | [-0.094, +0.015] | 0.2335 |
| mid | 1091 | 812 | +0.016 | [-0.048, +0.079] | 0.6836 |
| long | 1624 | 1301 | -0.048 | [-0.097, +0.001] | 0.1097 |
| short | 1702 | 1363 | +0.004 | [-0.046, +0.054] | 0.9062 |
| 1st half | 1663 | 912 | -0.025 | [-0.074, +0.025] | 0.4157 |
| 2nd half | 1663 | 942 | -0.019 | [-0.069, +0.031] | 0.5407 |
| USDJPY@M1 | 3326 | 1854 | -0.022 | [-0.057, +0.014] | 0.3133 |

Target before stop: 40% of events vs 41% baseline (excess -0.008, 90% CI [-0.022, +0.006]).
FDR: p 0.3133, BH q 0.6817 over 168 tests (every formation ever tested, the untested at p = 1).
Detected on 8829 bars of 4088478; 3326 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.5 ATR, closed at the horizon), after costs: 7653 trades, E -0.966R, 90% CI [-0.994, -0.938], PF 0.16, total -7392.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| USDJPY@M1 | 7653 | -7392.3 | 0.158 | 27 | ok |

_Run time 56 s._
