# xauusd_hour_0500_drift · REJECTED

XAUUSD 05:00 UTC hour closes up (timing). Claim: with the detected side, 0.5 ATR within 1 bars.
Tracks: XAUUSD × H1. Tested 2026-10-10, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.00 R, 90% CI top +0.02 < 0.1; as a trade -0.07R after costs on 2580

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2580 | 2580 | +0.000 | [-0.016, +0.016] | 1.0000 |
| high | 853 | 853 | +0.000 | [-0.027, +0.027] | 1.0000 |
| low | 972 | 972 | +0.000 | [-0.026, +0.026] | 1.0000 |
| mid | 755 | 755 | +0.000 | [-0.029, +0.029] | 1.0000 |
| long | 2580 | 2580 | +0.000 | [-0.016, +0.016] | 1.0000 |
| 1st half | 1290 | 1290 | +0.004 | [-0.018, +0.025] | 0.7841 |
| 2nd half | 1290 | 1290 | -0.004 | [-0.027, +0.019] | 0.7984 |
| XAUUSD@H1 | 2580 | 2580 | +0.000 | [-0.016, +0.016] | 1.0000 |

Target before stop: 34% of events vs 34% baseline (excess -0.000, 90% CI [-0.015, +0.015]).
FDR: p 1.0000, BH q 1.0000 over 213 tests (every formation ever tested, the untested at p = 1).
Detected on 2580 bars of 65510; 2580 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 0.5 ATR, closed at the horizon), after costs: 2580 trades, E -0.073R, 90% CI [-0.088, -0.058], PF 0.68, total -188.9R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 2580 | -188.9 | 0.685 | 0 | ok |

_Run time 6 s._
