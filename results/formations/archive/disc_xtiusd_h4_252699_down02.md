# disc_xtiusd_h4_252699_down02 · REJECTED

A steady fall of 1.5 ATR over 12 bars, before a 2-ATR move down within 6 bars (XTIUSD H4) (continuation). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XTIUSD × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: doesn't pay: excess +0.04 R (q 0.802), but as a trade -0.12R after costs, 90% CI top -0.07 < 0 on 1487

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 893 | 893 | +0.040 | [-0.030, +0.109] | 0.3507 |
| high | 303 | 303 | +0.083 | [-0.036, +0.203] | 0.2516 |
| low | 360 | 360 | -0.038 | [-0.146, +0.070] | 0.5637 |
| mid | 230 | 230 | +0.103 | [-0.040, +0.246] | 0.2341 |
| short | 893 | 893 | +0.040 | [-0.030, +0.109] | 0.3507 |
| 1st half | 446 | 446 | +0.085 | [-0.016, +0.186] | 0.1642 |
| 2nd half | 447 | 447 | -0.006 | [-0.103, +0.091] | 0.9203 |
| XTIUSD@H4 | 893 | 893 | +0.040 | [-0.030, +0.109] | 0.3507 |

Target before stop: 24% of events vs 21% baseline (excess +0.026, 90% CI [+0.002, +0.049]).
FDR: p 0.3507, BH q 0.8017 over 382 tests (every formation ever tested, the untested at p = 1).
Detected on 3954 bars of 13430; 893 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1487 trades, E -0.122R, 90% CI [-0.175, -0.070], PF 0.80, total -181.7R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XTIUSD@H4 | 1487 | -181.7 | 0.804 | 6 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 4 s._
