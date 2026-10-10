# xauusd_stoch_extreme_reversion · NEEDS_MORE_DATA

Gold stochastic-extreme reversal (reversal). Claim: with the detected side, 1.0 ATR within 10 bars.
Tracks: XAUUSD × H4. Tested 2026-10-10, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.03 R, q 0.890; as a trade -0.05R after costs on 389

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 255 | 255 | +0.028 | [-0.075, +0.132] | 0.6491 |
| high | 92 | 92 | -0.018 | [-0.193, +0.157] | 0.8663 |
| low | 95 | 95 | +0.037 | [-0.134, +0.208] | 0.7201 |
| mid | 68 | 68 | +0.079 | [-0.120, +0.278] | 0.5095 |
| long | 145 | 145 | +0.059 | [-0.079, +0.196] | 0.4807 |
| short | 110 | 110 | -0.011 | [-0.170, +0.147] | 0.9067 |
| 1st half | 127 | 127 | +0.043 | [-0.104, +0.191] | 0.6294 |
| 2nd half | 128 | 128 | +0.014 | [-0.132, +0.160] | 0.8741 |
| XAUUSD@H4 | 255 | 255 | +0.028 | [-0.075, +0.132] | 0.6491 |

Target before stop: 51% of events vs 49% baseline (excess +0.015, 90% CI [-0.037, +0.067]).
FDR: p 0.6491, BH q 0.8904 over 214 tests (every formation ever tested, the untested at p = 1).
Detected on 344 bars of 17428; 255 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 389 trades, E -0.049R, 90% CI [-0.130, +0.033], PF 0.91, total -18.9R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H4 | 389 | -18.9 | 0.905 | 0 | ok |

_Run time 6 s._
