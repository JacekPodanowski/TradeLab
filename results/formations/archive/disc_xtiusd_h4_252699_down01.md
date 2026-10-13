# disc_xtiusd_h4_252699_down01 · REJECTED

A steady rise of 1.8 ATR over 12 bars, before a 2-ATR move down within 6 bars (XTIUSD H4) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XTIUSD × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.03 R, 90% CI top +0.03 < 0.1; as a trade -0.13R after costs on 1649

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 915 | 915 | -0.034 | [-0.099, +0.031] | 0.3861 |
| high | 252 | 252 | -0.092 | [-0.210, +0.026] | 0.1997 |
| low | 450 | 450 | -0.026 | [-0.119, +0.068] | 0.6479 |
| mid | 213 | 213 | +0.017 | [-0.122, +0.156] | 0.8421 |
| short | 915 | 915 | -0.034 | [-0.099, +0.031] | 0.3861 |
| 1st half | 457 | 457 | -0.021 | [-0.112, +0.070] | 0.7030 |
| 2nd half | 458 | 458 | -0.047 | [-0.140, +0.046] | 0.4024 |
| XTIUSD@H4 | 915 | 915 | -0.034 | [-0.099, +0.031] | 0.3861 |

Target before stop: 18% of events vs 21% baseline (excess -0.028, 90% CI [-0.049, -0.007]).
FDR: p 0.3861, BH q - over 382 tests (every formation ever tested, the untested at p = 1).
Detected on 4251 bars of 13430; 915 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1649 trades, E -0.131R, 90% CI [-0.181, -0.081], PF 0.79, total -216.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XTIUSD@H4 | 1649 | -216.3 | 0.786 | 4 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 4 s._
