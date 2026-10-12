# xagusd_late_half_hour_momentum · REJECTED

Silver - the 15:00-15:30 ET half-hour continues into the close (continuation). Claim: with the detected side, 0.5 ATR within 30m.
Tracks: XAGUSD × M5. Tested 2026-10-12, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.00 R, 90% CI top +0.02 < 0.1; as a trade -0.78R after costs on 1689

**Claim warning:** random bars reach the 0.5-ATR target first 62% of the time (> 60%): a wider target makes it a real claim.

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2445 | 2445 | -0.001 | [-0.024, +0.022] | 0.9355 |
| high | 831 | 831 | +0.000 | [-0.039, +0.040] | 0.9890 |
| low | 876 | 876 | -0.014 | [-0.053, +0.025] | 0.5599 |
| mid | 738 | 738 | +0.012 | [-0.029, +0.054] | 0.6286 |
| long | 1236 | 1236 | -0.007 | [-0.040, +0.026] | 0.7262 |
| short | 1209 | 1209 | +0.005 | [-0.028, +0.037] | 0.8073 |
| 1st half | 1222 | 1222 | -0.011 | [-0.043, +0.022] | 0.5891 |
| 2nd half | 1223 | 1223 | +0.008 | [-0.024, +0.041] | 0.6683 |
| XAGUSD@M5 | 2445 | 2445 | -0.001 | [-0.024, +0.022] | 0.9355 |

Target before stop: 63% of events vs 62% baseline (excess +0.009, 90% CI [-0.007, +0.025]).
FDR: p 0.9355, BH q - over 248 tests (every formation ever tested, the untested at p = 1).
Detected on 2445 bars of 783835; 2445 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 0.5 ATR, closed at the horizon), after costs: 1689 trades, E -0.776R, 90% CI [-0.798, -0.753], PF 0.03, total -1310.0R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAGUSD@M5 | 1689 | -1310.0 | 0.033 | 756 | ok |

_Run time 12 s._
