# xauusd_midday_half_hour_momentum · REJECTED

Gold - the 11:30-12:00 ET half-hour continues into the close (continuation). Claim: with the detected side, 1.0 ATR within 4h.
Tracks: XAUUSD × M30. Tested 2026-10-12, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.00 R, 90% CI top +0.03 < 0.1; as a trade -0.11R after costs on 2574

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2574 | 2574 | -0.004 | [-0.033, +0.025] | 0.8251 |
| high | 892 | 892 | +0.028 | [-0.022, +0.078] | 0.3541 |
| low | 903 | 903 | -0.032 | [-0.081, +0.017] | 0.2789 |
| mid | 779 | 779 | -0.008 | [-0.061, +0.046] | 0.8126 |
| long | 1273 | 1273 | -0.005 | [-0.046, +0.036] | 0.8470 |
| short | 1301 | 1301 | -0.003 | [-0.044, +0.038] | 0.9043 |
| 1st half | 1287 | 1287 | -0.015 | [-0.057, +0.027] | 0.5541 |
| 2nd half | 1287 | 1287 | +0.007 | [-0.033, +0.048] | 0.7651 |
| XAUUSD@M30 | 2574 | 2574 | -0.004 | [-0.033, +0.025] | 0.8251 |

Target before stop: 38% of events vs 37% baseline (excess +0.015, 90% CI [-0.001, +0.030]).
FDR: p 0.8251, BH q 1.0000 over 248 tests (every formation ever tested, the untested at p = 1).
Detected on 2574 bars of 130966; 2574 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 2574 trades, E -0.113R, 90% CI [-0.142, -0.084], PF 0.76, total -291.0R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M30 | 2574 | -291.0 | 0.764 | 0 | ok |

_Run time 6 s._
