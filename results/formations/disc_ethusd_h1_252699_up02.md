# disc_ethusd_h1_252699_up02 · REJECTED

A tight range (1.2 ATR high to low) over 12 bars, before a 2-ATR move up within 6 bars (ETHUSD H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: ETHUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.04 R, 90% CI top +0.08 < 0.1; as a trade -0.29R after costs on 4042

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 3301 | 1935 | +0.042 | [+0.007, +0.078] | 0.0488 |
| high | 1065 | 676 | +0.076 | [+0.016, +0.136] | 0.0376 |
| low | 1295 | 823 | +0.020 | [-0.039, +0.078] | 0.5822 |
| mid | 941 | 677 | +0.036 | [-0.029, +0.101] | 0.3655 |
| long | 3301 | 1935 | +0.042 | [+0.007, +0.078] | 0.0488 |
| 1st half | 1650 | 968 | +0.036 | [-0.017, +0.089] | 0.2687 |
| 2nd half | 1651 | 968 | +0.049 | [+0.002, +0.096] | 0.0856 |
| ETHUSD@H1 | 3301 | 1935 | +0.042 | [+0.007, +0.078] | 0.0488 |

Target before stop: 19% of events vs 17% baseline (excess +0.024, 90% CI [+0.013, +0.035]).
FDR: p 0.0488, BH q 0.3151 over 481 tests (every formation ever tested, the untested at p = 1).
Detected on 12147 bars of 58022; 3301 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 4042 trades, E -0.295R, 90% CI [-0.324, -0.265], PF 0.54, total -1192.0R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| ETHUSD@H1 | 4042 | -1192.0 | 0.539 | 29 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |

_Run time 5 s._
