# disc_xtiusd_h1_252699_up04 · REJECTED

A steady rise of 1.9 ATR over 12 bars, before a 2-ATR move up within 6 bars (XTIUSD H1) (continuation). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XTIUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.02 R, 90% CI top +0.06 < 0.1; as a trade -0.15R after costs on 2814

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2240 | 1583 | +0.019 | [-0.024, +0.061] | 0.4759 |
| high | 664 | 511 | +0.043 | [-0.037, +0.123] | 0.3782 |
| low | 988 | 726 | -0.014 | [-0.079, +0.051] | 0.7306 |
| mid | 588 | 493 | +0.045 | [-0.036, +0.127] | 0.3625 |
| long | 2240 | 1583 | +0.019 | [-0.024, +0.061] | 0.4759 |
| 1st half | 1120 | 787 | +0.036 | [-0.024, +0.096] | 0.3284 |
| 2nd half | 1120 | 796 | +0.002 | [-0.060, +0.063] | 0.9673 |
| XTIUSD@H1 | 2240 | 1583 | +0.019 | [-0.024, +0.061] | 0.4759 |

Target before stop: 20% of events vs 20% baseline (excess +0.005, 90% CI [-0.008, +0.019]).
FDR: p 0.4759, BH q 0.8991 over 353 tests (every formation ever tested, the untested at p = 1).
Detected on 7227 bars of 51190; 2240 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 2814 trades, E -0.149R, 90% CI [-0.185, -0.114], PF 0.75, total -420.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XTIUSD@H1 | 2814 | -420.3 | 0.746 | 3 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 5 s._
