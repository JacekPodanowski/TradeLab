# disc_xauusd_h1_252699_up01 · REJECTED

A tight range (0.6 ATR high to low) over 12 bars, before a 2-ATR move up within 6 bars (XAUUSD H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XAUUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.04 < 0.1; as a trade -0.09R after costs on 4193

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 3390 | 2184 | +0.011 | [-0.022, +0.044] | 0.5725 |
| high | 936 | 678 | -0.012 | [-0.074, +0.051] | 0.7574 |
| low | 1436 | 1037 | -0.003 | [-0.054, +0.048] | 0.9266 |
| mid | 1018 | 801 | +0.053 | [-0.008, +0.113] | 0.1529 |
| long | 3390 | 2184 | +0.011 | [-0.022, +0.044] | 0.5725 |
| 1st half | 1695 | 1077 | -0.027 | [-0.072, +0.019] | 0.3346 |
| 2nd half | 1695 | 1108 | +0.049 | [+0.001, +0.098] | 0.0939 |
| XAUUSD@H1 | 3390 | 2184 | +0.011 | [-0.022, +0.044] | 0.5725 |

Target before stop: 18% of events vs 18% baseline (excess +0.000, 90% CI [-0.010, +0.011]).
FDR: p 0.5725, BH q 0.9131 over 284 tests (every formation ever tested, the untested at p = 1).
Detected on 11104 bars of 65510; 3390 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 4193 trades, E -0.086R, 90% CI [-0.115, -0.057], PF 0.84, total -360.2R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 4193 | -360.2 | 0.845 | 2 | ok |

_Run time 7 s._
