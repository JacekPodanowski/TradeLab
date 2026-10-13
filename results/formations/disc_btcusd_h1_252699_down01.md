# disc_btcusd_h1_252699_down01 · REJECTED

A tight range (0.4 ATR high to low) over 12 bars, before a 2-ATR move down within 6 bars (BTCUSD H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: BTCUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.03 R, 90% CI top +0.07 < 0.1; as a trade -0.28R after costs on 4579

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 3449 | 2003 | +0.032 | [-0.002, +0.065] | 0.1197 |
| high | 1136 | 746 | +0.013 | [-0.044, +0.071] | 0.7029 |
| low | 1415 | 871 | +0.051 | [-0.001, +0.104] | 0.1099 |
| mid | 898 | 655 | +0.024 | [-0.042, +0.090] | 0.5474 |
| short | 3449 | 2003 | +0.032 | [-0.002, +0.065] | 0.1197 |
| 1st half | 1724 | 984 | -0.000 | [-0.049, +0.049] | 0.9962 |
| 2nd half | 1725 | 1019 | +0.064 | [+0.018, +0.110] | 0.0231 |
| BTCUSD@H1 | 3449 | 2003 | +0.032 | [-0.002, +0.065] | 0.1197 |

Target before stop: 19% of events vs 18% baseline (excess +0.009, 90% CI [-0.002, +0.020]).
FDR: p 0.1197, BH q 0.4571 over 341 tests (every formation ever tested, the untested at p = 1).
Detected on 12483 bars of 59557; 3449 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 4579 trades, E -0.284R, 90% CI [-0.316, -0.252], PF 0.58, total -1302.2R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| BTCUSD@H1 | 4579 | -1302.2 | 0.579 | 503 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |

_Run time 9 s._
