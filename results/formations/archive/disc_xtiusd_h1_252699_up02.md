# disc_xtiusd_h1_252699_up02 · REJECTED

A tight range (0.8 ATR high to low) over 12 bars, before a 2-ATR move up within 6 bars (XTIUSD H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XTIUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.02 R, 90% CI top +0.05 < 0.1; as a trade -0.13R after costs on 3850

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2957 | 1910 | +0.015 | [-0.021, +0.051] | 0.4843 |
| high | 911 | 649 | +0.010 | [-0.054, +0.073] | 0.8003 |
| low | 1266 | 877 | +0.052 | [-0.004, +0.108] | 0.1294 |
| mid | 780 | 616 | -0.038 | [-0.107, +0.032] | 0.3717 |
| long | 2957 | 1910 | +0.015 | [-0.021, +0.051] | 0.4843 |
| 1st half | 1478 | 946 | +0.014 | [-0.037, +0.064] | 0.6608 |
| 2nd half | 1479 | 965 | +0.017 | [-0.034, +0.068] | 0.5826 |
| XTIUSD@H1 | 2957 | 1910 | +0.015 | [-0.021, +0.051] | 0.4843 |

Target before stop: 19% of events vs 19% baseline (excess +0.001, 90% CI [-0.011, +0.013]).
FDR: p 0.4843, BH q 0.9130 over 353 tests (every formation ever tested, the untested at p = 1).
Detected on 10205 bars of 51190; 2957 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 3850 trades, E -0.134R, 90% CI [-0.163, -0.105], PF 0.77, total -514.9R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XTIUSD@H1 | 3850 | -514.9 | 0.772 | 4 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 5 s._
