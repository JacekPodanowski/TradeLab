# ibs_daily_oversold_uptrend · REJECTED

Daily IBS oversold long in the EMA252 uptrend (reversal). Claim: with the detected side, 0.5 ATR within 20 bars.
Tracks: US500, NAS100 × H4. Tested 2026-10-10, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.06 R, 90% CI top +0.01 < 0.1; as a trade -0.08R after costs on 616

**Claim warning:** random bars reach the 0.5-ATR target first 68% of the time (> 60%): a wider target makes it a real claim.

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 475 | 327 | -0.055 | [-0.121, +0.011] | 0.1691 |
| high | 166 | 120 | -0.022 | [-0.132, +0.088] | 0.7384 |
| low | 182 | 140 | -0.091 | [-0.192, +0.010] | 0.1373 |
| mid | 127 | 101 | -0.047 | [-0.168, +0.074] | 0.5225 |
| long | 475 | 327 | -0.055 | [-0.121, +0.011] | 0.1691 |
| 1st half | 237 | 158 | -0.012 | [-0.104, +0.080] | 0.8300 |
| 2nd half | 238 | 169 | -0.098 | [-0.193, -0.003] | 0.0884 |
| NAS100@H4 | 241 | 241 | -0.055 | [-0.131, +0.022] | 0.2384 |
| US500@H4 | 234 | 234 | -0.055 | [-0.133, +0.022] | 0.2404 |

Target before stop: 64% of events vs 68% baseline (excess -0.037, 90% CI [-0.081, +0.007]).
FDR: p 0.1691, BH q - over 211 tests (every formation ever tested, the untested at p = 1).
Detected on 698 bars of 35324; 475 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 0.5 ATR, closed at the horizon), after costs: 616 trades, E -0.082R, 90% CI [-0.135, -0.030], PF 0.74, total -50.7R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| US500@H4 | 299 | -36.2 | 0.623 | 0 | ok |
| NAS100@H4 | 317 | -14.5 | 0.855 | 0 | ok |

_Run time 18 s._
