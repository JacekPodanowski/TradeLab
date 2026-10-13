# disc_gbpusd_h4_252699_down01 · REJECTED

A steady rise of 1.8 ATR over 12 bars, before a 2-ATR move down within 6 bars (GBPUSD H4) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: GBPUSD × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.00 R, 90% CI top +0.06 < 0.1; as a trade -0.06R after costs on 1782

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 994 | 994 | -0.002 | [-0.065, +0.062] | 0.9685 |
| high | 309 | 309 | -0.021 | [-0.133, +0.090] | 0.7511 |
| low | 392 | 392 | +0.063 | [-0.042, +0.167] | 0.3224 |
| mid | 293 | 293 | -0.067 | [-0.182, +0.049] | 0.3428 |
| short | 994 | 994 | -0.002 | [-0.065, +0.062] | 0.9685 |
| 1st half | 497 | 497 | -0.061 | [-0.149, +0.027] | 0.2545 |
| 2nd half | 497 | 497 | +0.058 | [-0.034, +0.150] | 0.2972 |
| GBPUSD@H4 | 994 | 994 | -0.002 | [-0.065, +0.062] | 0.9685 |

Target before stop: 19% of events vs 19% baseline (excess -0.001, 90% CI [-0.022, +0.019]).
FDR: p 0.9685, BH q 1.0000 over 369 tests (every formation ever tested, the untested at p = 1).
Detected on 4461 bars of 17258; 994 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1782 trades, E -0.059R, 90% CI [-0.108, -0.010], PF 0.90, total -104.9R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| GBPUSD@H4 | 1782 | -104.9 | 0.898 | 3 | ok |

_Run time 7 s._
