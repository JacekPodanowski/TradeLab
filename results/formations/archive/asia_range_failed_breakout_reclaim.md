# asia_range_failed_breakout_reclaim · REJECTED

Asia-session range failed-breakout reclaim (fade) (reversal). Claim: with the detected side, 1.0 ATR within 30 bars.
Tracks: XAUUSD, NAS100, EURUSD × M5, M15. Tested 2026-11-08, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.00 R, 90% CI top +0.04 < 0.1; as a trade -0.38R after costs on 1339

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1400 | 728 | -0.005 | [-0.053, +0.044] | 0.8714 |
| high | 416 | 266 | -0.020 | [-0.108, +0.068] | 0.7065 |
| low | 568 | 363 | -0.026 | [-0.096, +0.045] | 0.5474 |
| mid | 416 | 291 | +0.039 | [-0.044, +0.122] | 0.4384 |
| long | 628 | 351 | -0.018 | [-0.090, +0.054] | 0.6759 |
| short | 772 | 418 | +0.006 | [-0.059, +0.072] | 0.8745 |
| 1st half | 700 | 365 | +0.031 | [-0.037, +0.099] | 0.4528 |
| 2nd half | 700 | 364 | -0.041 | [-0.109, +0.028] | 0.3265 |
| EURUSD@M15 | 181 | 180 | +0.059 | [-0.063, +0.182] | 0.4230 |
| EURUSD@M5 | 243 | 242 | -0.070 | [-0.177, +0.037] | 0.2843 |
| NAS100@M15 | 225 | 225 | +0.030 | [-0.079, +0.138] | 0.6524 |
| NAS100@M5 | 313 | 312 | +0.011 | [-0.082, +0.104] | 0.8455 |
| XAUUSD@M15 | 183 | 182 | -0.072 | [-0.194, +0.050] | 0.3288 |
| XAUUSD@M5 | 255 | 255 | +0.010 | [-0.093, +0.114] | 0.8711 |

Target before stop: 50% of events vs 50% baseline (excess -0.004, 90% CI [-0.028, +0.021]).
FDR: p 0.8714, BH q 1.0000 over 660 tests (every formation ever tested, the untested at p = 1).
Detected on 1407 bars of 3187948; 1400 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 1339 trades, E -0.379R, 90% CI [-0.426, -0.332], PF 0.43, total -507.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M5 | 255 | -102.0 | 0.426 | 0 | ok |
| XAUUSD@M15 | 183 | -45.5 | 0.599 | 0 | ok |
| NAS100@M5 | 262 | -126.1 | 0.264 | 53 | ok |
| NAS100@M15 | 213 | -61.6 | 0.497 | 13 | ok |
| EURUSD@M5 | 245 | -143.3 | 0.274 | 0 | ok |
| EURUSD@M15 | 181 | -28.7 | 0.723 | 0 | ok |

_Run time 73 s._
