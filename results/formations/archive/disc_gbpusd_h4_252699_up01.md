# disc_gbpusd_h4_252699_up01 · REJECTED

A steady rise of 1.3 ATR over 12 bars, before a 2-ATR move up within 6 bars (GBPUSD H4) (continuation). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: GBPUSD × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.02 R, 90% CI top +0.04 < 0.1; as a trade -0.02R after costs on 1863

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1154 | 1154 | -0.017 | [-0.076, +0.043] | 0.6452 |
| high | 342 | 342 | +0.034 | [-0.074, +0.141] | 0.6051 |
| low | 463 | 463 | -0.039 | [-0.135, +0.057] | 0.5078 |
| mid | 349 | 349 | -0.037 | [-0.143, +0.070] | 0.5699 |
| long | 1154 | 1154 | -0.017 | [-0.076, +0.043] | 0.6452 |
| 1st half | 577 | 577 | +0.026 | [-0.059, +0.110] | 0.6196 |
| 2nd half | 577 | 577 | -0.059 | [-0.142, +0.024] | 0.2451 |
| GBPUSD@H4 | 1154 | 1154 | -0.017 | [-0.076, +0.043] | 0.6452 |

Target before stop: 20% of events vs 20% baseline (excess +0.000, 90% CI [-0.019, +0.020]).
FDR: p 0.6452, BH q - over 369 tests (every formation ever tested, the untested at p = 1).
Detected on 5453 bars of 17258; 1154 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1863 trades, E -0.022R, 90% CI [-0.068, +0.025], PF 0.96, total -40.2R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| GBPUSD@H4 | 1863 | -40.2 | 0.961 | 3 | ok |

_Run time 7 s._
