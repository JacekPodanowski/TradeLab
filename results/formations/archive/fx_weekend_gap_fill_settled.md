# fx_weekend_gap_fill_settled · REJECTED

FX weekend gap fill, measured after the reopen hour (reversal). Claim: with the detected side, 1.0 ATR within 24 bars.
Tracks: EURUSD, GBPUSD, USDJPY × H1. Tested 2026-10-23, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.03 R, 90% CI top +0.09 < 0.1; as a trade -0.05R after costs on 1061

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1122 | 626 | +0.035 | [-0.018, +0.087] | 0.2774 |
| high | 502 | 309 | -0.040 | [-0.124, +0.044] | 0.4369 |
| low | 284 | 209 | +0.030 | [-0.071, +0.132] | 0.6226 |
| mid | 336 | 256 | +0.150 | [+0.059, +0.241] | 0.0070 |
| long | 487 | 362 | +0.022 | [-0.057, +0.101] | 0.6515 |
| short | 635 | 465 | +0.045 | [-0.024, +0.113] | 0.2840 |
| 1st half | 561 | 332 | +0.004 | [-0.070, +0.077] | 0.9294 |
| 2nd half | 561 | 294 | +0.066 | [-0.010, +0.141] | 0.1538 |
| EURUSD@H1 | 310 | 285 | +0.019 | [-0.075, +0.113] | 0.7411 |
| GBPUSD@H1 | 339 | 311 | +0.060 | [-0.028, +0.148] | 0.2592 |
| USDJPY@H1 | 473 | 422 | +0.027 | [-0.047, +0.101] | 0.5498 |

Target before stop: 52% of events vs 50% baseline (excess +0.017, 90% CI [-0.009, +0.043]).
FDR: p 0.2774, BH q 0.6858 over 604 tests (every formation ever tested, the untested at p = 1).
Detected on 1158 bars of 206933; 1122 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 1061 trades, E -0.050R, 90% CI [-0.104, +0.004], PF 0.90, total -53.2R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| EURUSD@H1 | 285 | -20.2 | 0.863 | 0 | ok |
| GBPUSD@H1 | 316 | -15.5 | 0.903 | 0 | ok |
| USDJPY@H1 | 460 | -17.5 | 0.923 | 4 | ok |

_Run time 16 s._
