# commodity_trend_breakout · REJECTED

Commodity H4 Turtle-style 20-day breakout continuation (silver, oil, gas) (breakout). Claim: with the detected side, 1.0 ATR within 40 bars.
Tracks: XAGUSD, XTIUSD, XNGUSD × H4. Tested 2026-10-28, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.02 R, 90% CI top +0.10 < 0.1; as a trade -0.31R after costs on 1480

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 422 | 386 | +0.019 | [-0.061, +0.099] | 0.7019 |
| high | 179 | 173 | +0.070 | [-0.057, +0.197] | 0.3636 |
| low | 145 | 139 | +0.001 | [-0.138, +0.141] | 0.9860 |
| mid | 98 | 95 | -0.050 | [-0.214, +0.114] | 0.6135 |
| long | 250 | 236 | -0.046 | [-0.152, +0.060] | 0.4773 |
| short | 172 | 161 | +0.112 | [-0.014, +0.238] | 0.1435 |
| 1st half | 211 | 191 | +0.040 | [-0.074, +0.155] | 0.5613 |
| 2nd half | 211 | 195 | -0.003 | [-0.115, +0.109] | 0.9614 |
| XAGUSD@H4 | 157 | 157 | -0.085 | [-0.217, +0.046] | 0.2853 |
| XNGUSD@H4 | 137 | 137 | +0.074 | [-0.070, +0.219] | 0.3951 |
| XTIUSD@H4 | 128 | 128 | +0.086 | [-0.060, +0.233] | 0.3315 |

Target before stop: 52% of events vs 51% baseline (excess +0.009, 90% CI [-0.030, +0.049]).
FDR: p 0.7019, BH q 0.9769 over 616 tests (every formation ever tested, the untested at p = 1).
Detected on 1639 bars of 43624; 422 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 1480 trades, E -0.312R, 90% CI [-0.356, -0.269], PF 0.51, total -462.5R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAGUSD@H4 | 524 | -180.3 | 0.475 | 15 | ok |
| XTIUSD@H4 | 486 | -41.0 | 0.84 | 2 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XNGUSD@H4 | 470 | -241.2 | 0.302 | 24 | 15 of 120 months without bars (2016-04 .. 2017-06); 6 thin months (2017-07, 2018-07, 2019-03, 2019-04 ...) |

_Run time 15 s._
