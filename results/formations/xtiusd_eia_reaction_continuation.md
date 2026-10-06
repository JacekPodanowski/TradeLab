# xtiusd_eia_reaction_continuation · REJECTED

WTI after the Wednesday EIA inventory report, first reaction continues (timing). Claim: with the detected side, 0.5 ATR within 2h.
Tracks: XTIUSD × M15. Tested 2026-10-06, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.01 R, 90% CI top +0.05 < 0.1; as a trade -0.24R after costs on 373

**Claim warning:** random bars reach the 0.5-ATR target first 62% of the time (> 60%): a wider target makes it a real claim.

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 372 | 372 | -0.008 | [-0.070, +0.054] | 0.8316 |
| high | 142 | 142 | +0.033 | [-0.066, +0.132] | 0.5837 |
| low | 98 | 98 | -0.089 | [-0.215, +0.037] | 0.2424 |
| mid | 132 | 132 | +0.008 | [-0.097, +0.113] | 0.8994 |
| long | 198 | 198 | +0.030 | [-0.055, +0.114] | 0.5630 |
| short | 174 | 174 | -0.051 | [-0.143, +0.042] | 0.3637 |
| 1st half | 186 | 186 | -0.037 | [-0.126, +0.052] | 0.4907 |
| 2nd half | 186 | 186 | +0.021 | [-0.067, +0.109] | 0.6911 |
| XTIUSD@M15 | 372 | 372 | -0.008 | [-0.070, +0.054] | 0.8316 |

Target before stop: 61% of events vs 62% baseline (excess -0.008, 90% CI [-0.050, +0.033]).
FDR: p 0.8316, BH q 0.9645 over 114 tests (every formation ever tested, the untested at p = 1).
Detected on 372 bars of 204595; 372 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 0.5 ATR, closed at the horizon), after costs: 373 trades, E -0.240R, 90% CI [-0.299, -0.182], PF 0.44, total -89.7R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XTIUSD@M15 | 373 | -89.7 | 0.439 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 15 s._
