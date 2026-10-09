# bb_stretch_fade · REJECTED

Bollinger band-stretch fade (reversal). Claim: against the detected side, 1.0 ATR within 12 bars.
Tracks: XAUUSD, NAS100, XTIUSD × H1, H4. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.03 R, 90% CI top +0.02 < 0.1; as a trade -0.16R after costs on 1043

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1007 | 852 | -0.029 | [-0.082, +0.024] | 0.3614 |
| high | 376 | 341 | -0.046 | [-0.136, +0.044] | 0.4019 |
| low | 322 | 304 | -0.073 | [-0.161, +0.015] | 0.1742 |
| mid | 309 | 289 | +0.036 | [-0.054, +0.126] | 0.5064 |
| long | 442 | 399 | -0.009 | [-0.087, +0.070] | 0.8547 |
| short | 565 | 515 | -0.045 | [-0.116, +0.025] | 0.2910 |
| 1st half | 503 | 423 | -0.028 | [-0.106, +0.049] | 0.5490 |
| 2nd half | 504 | 429 | -0.030 | [-0.102, +0.041] | 0.4869 |
| NAS100@H1 | 370 | 366 | -0.078 | [-0.161, +0.005] | 0.1205 |
| NAS100@H4 | 35 | 35 | +0.266 | [-0.016, +0.548] | 0.1201 |
| XAUUSD@H1 | 266 | 266 | -0.034 | [-0.136, +0.068] | 0.5833 |
| XAUUSD@H4 | 46 | 46 | -0.098 | [-0.425, +0.228] | 0.6153 |
| XTIUSD@H1 | 264 | 262 | +0.027 | [-0.069, +0.123] | 0.6440 |
| XTIUSD@H4 | 26 | 26 | -0.130 | [-0.462, +0.202] | 0.5096 |

Target before stop: 44% of events vs 46% baseline (excess -0.016, 90% CI [-0.042, +0.009]).
FDR: p 0.3614, BH q 0.7005 over 162 tests (every formation ever tested, the untested at p = 1).
Detected on 1008 bars of 229562; 1007 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 1043 trades, E -0.156R, 90% CI [-0.207, -0.106], PF 0.71, total -163.2R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 266 | -33.1 | 0.776 | 0 | ok |
| XAUUSD@H4 | 58 | -11.1 | 0.696 | 0 | ok |
| NAS100@H1 | 375 | -72.6 | 0.652 | 0 | ok |
| NAS100@H4 | 44 | +9.5 | 1.583 | 0 | ok |
| XTIUSD@H1 | 271 | -46.9 | 0.669 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H4 | 29 | -8.9 | 0.518 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 106 s._
