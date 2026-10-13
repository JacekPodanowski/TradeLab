# disc_xtiusd_h1_252699_down04 · REJECTED

A steady rise of 2.6 ATR over 12 bars, before a 2-ATR move down within 6 bars (XTIUSD H1) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XTIUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.03 R, 90% CI top +0.08 < 0.1; as a trade -0.17R after costs on 2344

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1501 | 1210 | +0.028 | [-0.024, +0.080] | 0.3760 |
| high | 444 | 371 | -0.017 | [-0.112, +0.079] | 0.7741 |
| low | 657 | 538 | +0.027 | [-0.051, +0.105] | 0.5658 |
| mid | 400 | 365 | +0.079 | [-0.025, +0.183] | 0.2123 |
| short | 1501 | 1210 | +0.028 | [-0.024, +0.080] | 0.3760 |
| 1st half | 750 | 603 | +0.059 | [-0.016, +0.133] | 0.1981 |
| 2nd half | 751 | 607 | -0.002 | [-0.075, +0.071] | 0.9571 |
| XTIUSD@H1 | 1501 | 1210 | +0.028 | [-0.024, +0.080] | 0.3760 |

Target before stop: 22% of events vs 22% baseline (excess +0.006, 90% CI [-0.011, +0.023]).
FDR: p 0.3760, BH q 0.8120 over 353 tests (every formation ever tested, the untested at p = 1).
Detected on 4187 bars of 51190; 1501 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 2344 trades, E -0.174R, 90% CI [-0.217, -0.132], PF 0.73, total -409.0R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XTIUSD@H1 | 2344 | -409.0 | 0.728 | 3 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 4 s._
