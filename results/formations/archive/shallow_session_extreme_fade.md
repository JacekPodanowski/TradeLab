# shallow_session_extreme_fade · REJECTED

Shallow early-session extreme fade (reversal). Claim: with the detected side, 0.5 ATR within 20 bars.
Tracks: NAS100, US500 × M15. Tested 2026-10-30, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.02 R, 90% CI top +0.04 < 0.1; as a trade -0.17R after costs on 2772

**Claim warning:** random bars reach the 0.5-ATR target first 66% of the time (> 60%): a wider target makes it a real claim.

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2453 | 1666 | +0.015 | [-0.012, +0.043] | 0.3474 |
| high | 1136 | 796 | +0.006 | [-0.034, +0.046] | 0.8110 |
| low | 537 | 413 | +0.004 | [-0.052, +0.060] | 0.9159 |
| mid | 780 | 616 | +0.038 | [-0.008, +0.083] | 0.1714 |
| long | 1317 | 910 | +0.028 | [-0.009, +0.064] | 0.2073 |
| short | 1136 | 807 | +0.001 | [-0.040, +0.042] | 0.9678 |
| 1st half | 1226 | 833 | -0.001 | [-0.040, +0.037] | 0.9585 |
| 2nd half | 1227 | 833 | +0.032 | [-0.006, +0.070] | 0.1660 |
| NAS100@M15 | 1127 | 1125 | +0.013 | [-0.021, +0.047] | 0.5351 |
| US500@M15 | 1326 | 1323 | +0.018 | [-0.014, +0.049] | 0.3602 |

Target before stop: 68% of events vs 66% baseline (excess +0.010, 90% CI [-0.008, +0.028]).
FDR: p 0.3474, BH q 0.7425 over 625 tests (every formation ever tested, the untested at p = 1).
Detected on 2800 bars of 518815; 2453 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 0.5 ATR, closed at the horizon), after costs: 2772 trades, E -0.174R, 90% CI [-0.199, -0.149], PF 0.55, total -482.5R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M15 | 1258 | -133.8 | 0.7 | 4 | ok |
| US500@M15 | 1514 | -348.7 | 0.446 | 10 | ok |

_Run time 16 s._
