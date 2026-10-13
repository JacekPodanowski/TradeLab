# disc_eurusd_h1_252699_down01 · REJECTED

A tight range (0.4 ATR high to low) over 12 bars, before a 2-ATR move down within 6 bars (EURUSD H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: EURUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.05 < 0.1; as a trade -0.09R after costs on 4205

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 3246 | 2143 | +0.013 | [-0.022, +0.048] | 0.5442 |
| high | 846 | 648 | +0.070 | [+0.001, +0.139] | 0.0936 |
| low | 1391 | 1014 | +0.035 | [-0.020, +0.090] | 0.2919 |
| mid | 1009 | 812 | -0.065 | [-0.128, -0.003] | 0.0841 |
| short | 3246 | 2143 | +0.013 | [-0.022, +0.048] | 0.5442 |
| 1st half | 1623 | 1061 | +0.001 | [-0.049, +0.051] | 0.9704 |
| 2nd half | 1623 | 1082 | +0.025 | [-0.025, +0.074] | 0.4108 |
| EURUSD@H1 | 3246 | 2143 | +0.013 | [-0.022, +0.048] | 0.5442 |

Target before stop: 20% of events vs 19% baseline (excess +0.014, 90% CI [+0.003, +0.025]).
FDR: p 0.5442, BH q 0.9300 over 301 tests (every formation ever tested, the untested at p = 1).
Detected on 10327 bars of 68978; 3246 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 4205 trades, E -0.089R, 90% CI [-0.120, -0.058], PF 0.85, total -372.9R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| EURUSD@H1 | 4205 | -372.9 | 0.852 | 1 | ok |

_Run time 7 s._
