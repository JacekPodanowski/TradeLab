# tokyo_open_range_break_usdjpy · REJECTED

Tokyo opening-range breakout continuation (USDJPY, range-size + HTF-trend filtered) (breakout). Claim: with the detected side, 1.5 ATR within 16 bars.
Tracks: USDJPY × M15. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.20 R, 90% CI top -0.05 < 0.1; as a trade -0.23R after costs on 244

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 170 | 127 | -0.196 | [-0.343, -0.050] | 0.0284 |
| high | 140 | 109 | -0.167 | [-0.326, -0.007] | 0.0856 |
| low | 8 | 7 | -0.055 | [-0.999, +0.889] | 0.9136 |
| mid | 22 | 21 | -0.434 | [-0.821, -0.046] | 0.0680 |
| long | 77 | 59 | -0.343 | [-0.548, -0.138] | 0.0069 |
| short | 93 | 71 | -0.074 | [-0.287, +0.138] | 0.5602 |
| 1st half | 85 | 63 | -0.236 | [-0.435, -0.037] | 0.0516 |
| 2nd half | 85 | 64 | -0.156 | [-0.375, +0.064] | 0.2404 |
| USDJPY@M15 | 170 | 127 | -0.196 | [-0.343, -0.050] | 0.0284 |

Target before stop: 31% of events vs 38% baseline (excess -0.078, 90% CI [-0.137, -0.019]).
FDR: p 0.0284, BH q 0.1592 over 168 tests (every formation ever tested, the untested at p = 1).
Detected on 287 bars of 274604; 170 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.5 ATR, closed at the horizon), after costs: 244 trades, E -0.229R, 90% CI [-0.338, -0.120], PF 0.67, total -55.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| USDJPY@M15 | 244 | -55.8 | 0.669 | 0 | ok |

_Run time 37 s._
