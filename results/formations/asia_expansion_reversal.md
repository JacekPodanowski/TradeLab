# asia_expansion_reversal · REJECTED

Asia-session range-expansion reversal (reversal). Claim: with the detected side, 0.5 ATR within 6 bars.
Tracks: NAS100 × M5. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: edge +0.03 R (q 0.001) doesn't pay: -0.52R after costs; with a 2.82-ATR stop -0.31R

**Claim warning:** random bars reach the 0.5-ATR target first 64% of the time (> 60%): a wider target makes it a real claim.

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 10668 | 2565 | +0.028 | [+0.017, +0.040] | 0.0000 |
| high | 3705 | 1148 | +0.021 | [+0.002, +0.040] | 0.0719 |
| low | 3817 | 1231 | +0.034 | [+0.015, +0.053] | 0.0030 |
| mid | 3146 | 1264 | +0.031 | [+0.011, +0.051] | 0.0103 |
| long | 5430 | 2358 | +0.016 | [-0.000, +0.031] | 0.1000 |
| short | 5238 | 2362 | +0.042 | [+0.026, +0.058] | 0.0000 |
| 1st half | 5334 | 1260 | +0.032 | [+0.016, +0.048] | 0.0007 |
| 2nd half | 5334 | 1305 | +0.025 | [+0.009, +0.041] | 0.0096 |
| NAS100@M5 | 10668 | 2565 | +0.028 | [+0.017, +0.040] | 0.0000 |

Target before stop: 66% of events vs 64% baseline (excess +0.028, 90% CI [+0.020, +0.035]).
FDR: p 0.0000, BH q 0.0011 over 300 tests (every formation ever tested, the untested at p = 1).
Detected on 13245 bars of 778012; 10668 events after the no-overlap rule.

## Mini-backtest

The claim as a trade (1-ATR stop, target 0.5 ATR, closed at the horizon), after costs: 10830 trades, E -0.524R, 90% CI [-0.534, -0.514], PF 0.10, total -5674.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M5 | 10830 | -5674.8 | 0.104 | 2415 | ok |

Costs 0.565 ATR a round trip, so the claim was traded once more with a 2.82-ATR stop (5 x the costs): 11596 trades, E -0.308R, 90% CI [-0.317, -0.300], PF 0.1: rejected.

_Run time 22 s._
