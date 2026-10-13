# disc_xrpusd_h4_252699_down01 · REJECTED

A tight range (0.7 ATR high to low) over 12 bars, before a 2-ATR move down within 6 bars (XRPUSD H4) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XRPUSD × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.03 R, 90% CI top +0.08 < 0.1; as a trade -0.59R after costs on 2021

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1232 | 1232 | +0.027 | [-0.029, +0.082] | 0.4268 |
| high | 336 | 336 | +0.024 | [-0.075, +0.123] | 0.6941 |
| low | 549 | 549 | +0.044 | [-0.044, +0.132] | 0.4128 |
| mid | 347 | 347 | +0.003 | [-0.098, +0.104] | 0.9646 |
| short | 1232 | 1232 | +0.027 | [-0.029, +0.082] | 0.4268 |
| 1st half | 616 | 616 | +0.017 | [-0.061, +0.095] | 0.7174 |
| 2nd half | 616 | 616 | +0.036 | [-0.043, +0.116] | 0.4490 |
| XRPUSD@H4 | 1232 | 1232 | +0.027 | [-0.029, +0.082] | 0.4268 |

Target before stop: 20% of events vs 18% baseline (excess +0.014, 90% CI [-0.004, +0.033]).
FDR: p 0.4268, BH q 0.8637 over 502 tests (every formation ever tested, the untested at p = 1).
Detected on 6080 bars of 13672; 1232 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 2021 trades, E -0.591R, 90% CI [-0.633, -0.549], PF 0.30, total -1195.1R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XRPUSD@H4 | 2021 | -1195.1 | 0.299 | 393 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |

_Run time 4 s._
