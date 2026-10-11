# hidden_bull_div_xau_m1 · REJECTED

Hidden bullish divergence (XAUUSD M1, continuation) (continuation). Claim: with the detected side, 1.0 ATR within 15 bars.
Tracks: XAUUSD × M1. Tested 2026-10-11, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: edge +0.01 R (q 0.032) doesn't pay: -0.54R after costs; with a 3.1-ATR stop -0.23R

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 125794 | 2595 | +0.009 | [+0.004, +0.013] | 0.0024 |
| high | 43722 | 2499 | +0.010 | [+0.002, +0.019] | 0.0395 |
| low | 44102 | 2343 | +0.007 | [-0.001, +0.015] | 0.1670 |
| mid | 37970 | 2517 | +0.009 | [+0.000, +0.018] | 0.0897 |
| long | 125794 | 2595 | +0.009 | [+0.004, +0.013] | 0.0024 |
| 1st half | 62897 | 1301 | +0.009 | [+0.003, +0.016] | 0.0200 |
| 2nd half | 62897 | 1295 | +0.008 | [+0.001, +0.015] | 0.0491 |
| XAUUSD@M1 | 125794 | 2595 | +0.009 | [+0.004, +0.013] | 0.0024 |

Target before stop: 50% of events vs 49% baseline (excess +0.005, 90% CI [+0.002, +0.007]).
FDR: p 0.0024, BH q 0.0320 over 228 tests (every formation ever tested, the untested at p = 1).
Detected on 254698 bars of 3904736; 125794 events after the no-overlap rule.

## Mini-backtest

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 225562 trades, E -0.538R, 90% CI [-0.545, -0.531], PF 0.21, total -121368.5R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M1 | 225562 | -121368.5 | 0.207 | 457 | ok |

Costs 0.619 ATR a round trip, so the claim was traded once more with a 3.1-ATR stop (5 x the costs): 181609 trades, E -0.233R, 90% CI [-0.236, -0.229], PF 0.24: rejected.

_Run time 217 s._
