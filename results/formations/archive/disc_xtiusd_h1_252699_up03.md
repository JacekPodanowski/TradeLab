# disc_xtiusd_h1_252699_up03 · REJECTED

A steady fall of 2.2 ATR over 12 bars, before a 2-ATR move up within 6 bars (XTIUSD H1) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XTIUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.04 R, 90% CI top +0.09 < 0.1; as a trade -0.10R after costs on 2555

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1748 | 1382 | +0.043 | [-0.006, +0.093] | 0.1475 |
| high | 624 | 507 | +0.049 | [-0.031, +0.130] | 0.3142 |
| low | 644 | 534 | +0.158 | [+0.074, +0.243] | 0.0020 |
| mid | 480 | 421 | -0.119 | [-0.210, -0.028] | 0.0320 |
| long | 1748 | 1382 | +0.043 | [-0.006, +0.093] | 0.1475 |
| 1st half | 874 | 693 | +0.055 | [-0.015, +0.126] | 0.1954 |
| 2nd half | 874 | 689 | +0.031 | [-0.038, +0.101] | 0.4555 |
| XTIUSD@H1 | 1748 | 1382 | +0.043 | [-0.006, +0.093] | 0.1475 |

Target before stop: 22% of events vs 21% baseline (excess +0.014, 90% CI [-0.002, +0.030]).
FDR: p 0.1475, BH q 0.4993 over 353 tests (every formation ever tested, the untested at p = 1).
Detected on 4793 bars of 51190; 1748 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 2555 trades, E -0.104R, 90% CI [-0.142, -0.066], PF 0.82, total -266.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XTIUSD@H1 | 2555 | -266.3 | 0.823 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 4 s._
