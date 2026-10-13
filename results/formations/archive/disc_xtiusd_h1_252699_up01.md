# disc_xtiusd_h1_252699_up01 · REJECTED

A tight range (0.9 ATR high to low) over 12 bars, before a 2-ATR move up within 6 bars (XTIUSD H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XTIUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.05 < 0.1; as a trade -0.11R after costs on 3645

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2666 | 1813 | +0.012 | [-0.027, +0.051] | 0.6193 |
| high | 867 | 630 | -0.065 | [-0.132, +0.002] | 0.1128 |
| low | 1085 | 812 | +0.048 | [-0.014, +0.111] | 0.2038 |
| mid | 714 | 580 | +0.049 | [-0.028, +0.126] | 0.2972 |
| long | 2666 | 1813 | +0.012 | [-0.027, +0.051] | 0.6193 |
| 1st half | 1333 | 903 | +0.008 | [-0.047, +0.062] | 0.8151 |
| 2nd half | 1333 | 910 | +0.016 | [-0.040, +0.072] | 0.6418 |
| XTIUSD@H1 | 2666 | 1813 | +0.012 | [-0.027, +0.051] | 0.6193 |

Target before stop: 21% of events vs 21% baseline (excess +0.007, 90% CI [-0.005, +0.020]).
FDR: p 0.6193, BH q 0.9629 over 353 tests (every formation ever tested, the untested at p = 1).
Detected on 8480 bars of 51190; 2666 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 3645 trades, E -0.115R, 90% CI [-0.146, -0.084], PF 0.80, total -418.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XTIUSD@H1 | 3645 | -418.8 | 0.805 | 2 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 5 s._
