# liquidity_sweep_reversal_xauusd · REJECTED

Single-candle liquidity sweep reversal (XAUUSD) (reversal). Claim: with the detected side, 1.0 ATR within 10 bars.
Tracks: XAUUSD × M15. Tested 2026-11-05, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.00 R, 90% CI top +0.01 < 0.1; as a trade -0.17R after costs on 14180

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 12248 | 2579 | -0.002 | [-0.015, +0.010] | 0.7482 |
| high | 4158 | 1411 | +0.006 | [-0.016, +0.028] | 0.6372 |
| low | 4450 | 1467 | -0.005 | [-0.026, +0.017] | 0.7159 |
| mid | 3640 | 1564 | -0.010 | [-0.034, +0.014] | 0.5098 |
| long | 6082 | 2547 | +0.002 | [-0.019, +0.023] | 0.8713 |
| short | 6166 | 2552 | -0.007 | [-0.027, +0.013] | 0.5732 |
| 1st half | 6124 | 1315 | -0.009 | [-0.027, +0.009] | 0.3953 |
| 2nd half | 6124 | 1265 | +0.004 | [-0.014, +0.022] | 0.6977 |
| XAUUSD@M15 | 12248 | 2579 | -0.002 | [-0.015, +0.010] | 0.7482 |

Target before stop: 45% of events vs 46% baseline (excess -0.004, 90% CI [-0.010, +0.003]).
FDR: p 0.7482, BH q 1.0000 over 644 tests (every formation ever tested, the untested at p = 1).
Detected on 19931 bars of 261780; 12248 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 14180 trades, E -0.170R, 90% CI [-0.183, -0.157], PF 0.69, total -2410.9R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M15 | 14180 | -2410.9 | 0.691 | 7 | ok |

_Run time 16 s._
