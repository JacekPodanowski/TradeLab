# xtiusd_eia_third_halfhour_momentum · REJECTED

XTIUSD EIA-day third half-hour momentum (continuation). Claim: with the detected side, 1.0 ATR within 20 bars.
Tracks: XTIUSD × M15. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: doesn't pay: excess +0.07 R (q 0.361), but as a trade -0.16R after costs, 90% CI top -0.10 < 0 on 703

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 536 | 448 | +0.073 | [+0.003, +0.143] | 0.0872 |
| high | 200 | 177 | +0.145 | [+0.031, +0.259] | 0.0364 |
| low | 155 | 126 | +0.002 | [-0.135, +0.139] | 0.9766 |
| mid | 181 | 163 | +0.053 | [-0.068, +0.174] | 0.4724 |
| long | 271 | 271 | +0.074 | [-0.026, +0.174] | 0.2234 |
| short | 265 | 265 | +0.071 | [-0.030, +0.172] | 0.2457 |
| 1st half | 268 | 226 | +0.042 | [-0.060, +0.143] | 0.4974 |
| 2nd half | 268 | 222 | +0.104 | [+0.007, +0.201] | 0.0785 |
| XTIUSD@M15 | 536 | 448 | +0.073 | [+0.003, +0.143] | 0.0872 |

Target before stop: 53% of events vs 50% baseline (excess +0.036, 90% CI [+0.001, +0.071]).
FDR: p 0.0872, BH q 0.3608 over 269 tests (every formation ever tested, the untested at p = 1).
Detected on 882 bars of 204595; 536 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 703 trades, E -0.158R, 90% CI [-0.217, -0.100], PF 0.71, total -111.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XTIUSD@M15 | 703 | -111.3 | 0.715 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 5 s._
