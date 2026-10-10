# eurusd_hour_0200_drift · REJECTED

EURUSD 02:00 UTC hour closes up (timing). Claim: with the detected side, 0.5 ATR within 1 bars.
Tracks: EURUSD × H1. Tested 2026-10-10, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.00 R, 90% CI top +0.01 < 0.1; as a trade -0.06R after costs on 2591

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2591 | 2591 | +0.000 | [-0.013, +0.013] | 1.0000 |
| high | 814 | 814 | +0.000 | [-0.023, +0.023] | 1.0000 |
| low | 992 | 992 | +0.000 | [-0.022, +0.022] | 1.0000 |
| mid | 785 | 785 | +0.000 | [-0.023, +0.023] | 1.0000 |
| long | 2591 | 2591 | +0.000 | [-0.013, +0.013] | 1.0000 |
| 1st half | 1295 | 1295 | +0.006 | [-0.012, +0.025] | 0.5532 |
| 2nd half | 1296 | 1296 | -0.006 | [-0.025, +0.012] | 0.5708 |
| EURUSD@H1 | 2591 | 2591 | +0.000 | [-0.013, +0.013] | 1.0000 |

Target before stop: 26% of events vs 26% baseline (excess +0.000, 90% CI [-0.014, +0.014]).
FDR: p 1.0000, BH q 1.0000 over 213 tests (every formation ever tested, the untested at p = 1).
Detected on 2591 bars of 68978; 2591 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 0.5 ATR, closed at the horizon), after costs: 2591 trades, E -0.060R, 90% CI [-0.073, -0.047], PF 0.69, total -155.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| EURUSD@H1 | 2591 | -155.8 | 0.69 | 0 | ok |

_Run time 8 s._
