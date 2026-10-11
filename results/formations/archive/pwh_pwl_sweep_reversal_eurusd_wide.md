# pwh_pwl_sweep_reversal_eurusd_wide · NEEDS_MORE_DATA

Previous-week high/low sweep and reversal, EURUSD only (widened) (reversal). Claim: with the detected side, 1.5 ATR within 2d.
Tracks: EURUSD × H1, H4. Tested 2026-10-06, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.07 R, q 0.348; as a trade -0.03R after costs on 1773

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1003 | 716 | +0.068 | [+0.002, +0.133] | 0.0908 |
| high | 355 | 282 | +0.003 | [-0.109, +0.116] | 0.9606 |
| low | 314 | 250 | +0.080 | [-0.036, +0.196] | 0.2540 |
| mid | 334 | 286 | +0.124 | [+0.016, +0.233] | 0.0599 |
| long | 536 | 389 | +0.053 | [-0.037, +0.143] | 0.3334 |
| short | 467 | 331 | +0.084 | [-0.012, +0.181] | 0.1515 |
| 1st half | 501 | 355 | +0.059 | [-0.034, +0.152] | 0.2983 |
| 2nd half | 502 | 362 | +0.076 | [-0.017, +0.170] | 0.1766 |
| EURUSD@H1 | 619 | 615 | +0.071 | [-0.009, +0.152] | 0.1439 |
| EURUSD@H4 | 384 | 384 | +0.062 | [-0.034, +0.158] | 0.2897 |

Target before stop: 39% of events vs 36% baseline (excess +0.028, 90% CI [+0.001, +0.054]).
FDR: p 0.0908, BH q 0.3481 over 133 tests (every formation ever tested, the untested at p = 1).
Detected on 1972 bars of 85730; 1003 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.5 ATR, closed at the horizon), after costs: 1773 trades, E -0.034R, 90% CI [-0.086, +0.018], PF 0.94, total -60.0R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| EURUSD@H1 | 1201 | -43.4 | 0.94 | 0 | ok |
| EURUSD@H4 | 572 | -16.6 | 0.947 | 0 | ok |

_Run time 44 s._
