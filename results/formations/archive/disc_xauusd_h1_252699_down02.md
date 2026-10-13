# disc_xauusd_h1_252699_down02 · REJECTED

A tight range (0.9 ATR high to low) over 12 bars, before a 2-ATR move down within 6 bars (XAUUSD H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XAUUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.04 < 0.1; as a trade -0.11R after costs on 4308

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 3453 | 2170 | +0.006 | [-0.026, +0.039] | 0.7501 |
| high | 995 | 705 | -0.006 | [-0.068, +0.055] | 0.8628 |
| low | 1453 | 1022 | +0.018 | [-0.033, +0.070] | 0.5533 |
| mid | 1005 | 787 | +0.002 | [-0.058, +0.061] | 0.9666 |
| short | 3453 | 2170 | +0.006 | [-0.026, +0.039] | 0.7501 |
| 1st half | 1726 | 1078 | +0.036 | [-0.010, +0.082] | 0.1957 |
| 2nd half | 1727 | 1092 | -0.023 | [-0.070, +0.023] | 0.4087 |
| XAUUSD@H1 | 3453 | 2170 | +0.006 | [-0.026, +0.039] | 0.7501 |

Target before stop: 18% of events vs 18% baseline (excess +0.002, 90% CI [-0.008, +0.013]).
FDR: p 0.7501, BH q 0.9920 over 284 tests (every formation ever tested, the untested at p = 1).
Detected on 12164 bars of 65510; 3453 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 4308 trades, E -0.109R, 90% CI [-0.138, -0.079], PF 0.81, total -469.0R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 4308 | -469.0 | 0.812 | 6 | ok |

_Run time 6 s._
