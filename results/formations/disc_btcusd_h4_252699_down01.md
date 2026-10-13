# disc_btcusd_h4_252699_down01 · REJECTED

A tight range (1.5 ATR high to low) over 12 bars, before a 2-ATR move down within 6 bars (BTCUSD H4) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: BTCUSD × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: doesn't pay: excess +0.04 R (q 0.683), but as a trade -0.15R after costs, 90% CI top -0.10 < 0 on 1683

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1204 | 1204 | +0.042 | [-0.018, +0.102] | 0.2454 |
| high | 417 | 417 | -0.058 | [-0.156, +0.040] | 0.3304 |
| low | 495 | 495 | +0.099 | [+0.003, +0.195] | 0.0903 |
| mid | 292 | 292 | +0.088 | [-0.030, +0.207] | 0.2194 |
| short | 1204 | 1204 | +0.042 | [-0.018, +0.102] | 0.2454 |
| 1st half | 602 | 602 | +0.047 | [-0.040, +0.133] | 0.3769 |
| 2nd half | 602 | 602 | +0.037 | [-0.044, +0.119] | 0.4508 |
| BTCUSD@H4 | 1204 | 1204 | +0.042 | [-0.018, +0.102] | 0.2454 |

Target before stop: 22% of events vs 19% baseline (excess +0.028, 90% CI [+0.008, +0.047]).
FDR: p 0.2454, BH q 0.6834 over 377 tests (every formation ever tested, the untested at p = 1).
Detected on 5493 bars of 15282; 1204 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1683 trades, E -0.148R, 90% CI [-0.198, -0.098], PF 0.76, total -249.0R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| BTCUSD@H4 | 1683 | -249.0 | 0.762 | 1 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |

_Run time 6 s._
