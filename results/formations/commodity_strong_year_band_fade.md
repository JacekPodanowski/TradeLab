# commodity_strong_year_band_fade · REJECTED

Oil and gas breaks above the Keltner band in a strong year fail (producers hedge into the rally) (reversal). Claim: with the detected side, 1.0 ATR within 1d.
Tracks: XTIUSD, XNGUSD × H1, H4. Tested 2026-10-17, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.03 R, 90% CI top +0.04 < 0.1; as a trade -0.44R after costs on 674

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 466 | 351 | -0.035 | [-0.110, +0.041] | 0.4481 |
| high | 224 | 178 | -0.164 | [-0.277, -0.050] | 0.0184 |
| low | 140 | 115 | +0.091 | [-0.041, +0.222] | 0.2569 |
| mid | 102 | 93 | +0.077 | [-0.088, +0.241] | 0.4406 |
| short | 466 | 351 | -0.035 | [-0.110, +0.041] | 0.4481 |
| 1st half | 233 | 176 | -0.068 | [-0.172, +0.035] | 0.2759 |
| 2nd half | 233 | 176 | -0.001 | [-0.111, +0.109] | 0.9867 |
| XNGUSD@H1 | 217 | 217 | -0.147 | [-0.258, -0.037] | 0.0286 |
| XNGUSD@H4 | 73 | 73 | -0.079 | [-0.270, +0.112] | 0.4916 |
| XTIUSD@H1 | 132 | 132 | +0.116 | [-0.026, +0.258] | 0.1785 |
| XTIUSD@H4 | 44 | 44 | +0.143 | [-0.097, +0.383] | 0.3211 |

Target before stop: 47% of events vs 47% baseline (excess -0.001, 90% CI [-0.039, +0.037]).
FDR: p 0.4481, BH q 0.8430 over 587 tests (every formation ever tested, the untested at p = 1).
Detected on 701 bars of 127229; 466 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 674 trades, E -0.444R, 90% CI [-0.512, -0.376], PF 0.41, total -299.2R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XTIUSD@H1 | 194 | -24.8 | 0.773 | 4 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H4 | 57 | +4.0 | 1.175 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XNGUSD@H1 | 310 | -224.4 | 0.225 | 27 | 15 of 120 months without bars (2016-04 .. 2017-06); 6 thin months (2017-07, 2018-07, 2019-03, 2019-04 ...) |
| XNGUSD@H4 | 113 | -54.0 | 0.377 | 6 | 15 of 120 months without bars (2016-04 .. 2017-06); 6 thin months (2017-07, 2018-07, 2019-03, 2019-04 ...) |

_Run time 58 s._
