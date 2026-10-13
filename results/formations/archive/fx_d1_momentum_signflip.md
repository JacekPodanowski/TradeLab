# fx_d1_momentum_signflip · NEEDS_MORE_DATA

FX daily time-series momentum sign-flip continues (continuation). Claim: with the detected side, 2.0 ATR within 30 bars.
Tracks: EURUSD, USDJPY × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess -0.05 R, q -; as a trade -0.16R after costs on 149

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 144 | 140 | -0.050 | [-0.239, +0.139] | 0.6598 |
| high | 40 | 38 | -0.000 | [-0.376, +0.375] | 0.9987 |
| low | 60 | 59 | -0.021 | [-0.326, +0.284] | 0.9088 |
| mid | 44 | 44 | -0.136 | [-0.474, +0.202] | 0.5025 |
| long | 74 | 74 | +0.087 | [-0.193, +0.367] | 0.6065 |
| short | 70 | 70 | -0.196 | [-0.448, +0.056] | 0.2001 |
| 1st half | 72 | 68 | -0.095 | [-0.363, +0.172] | 0.5544 |
| 2nd half | 72 | 72 | -0.005 | [-0.278, +0.267] | 0.9734 |
| EURUSD@H4 | 61 | 61 | -0.207 | [-0.480, +0.067] | 0.2114 |
| USDJPY@H4 | 83 | 82 | +0.065 | [-0.197, +0.326] | 0.6824 |

Target before stop: 31% of events vs 33% baseline (excess -0.020, 90% CI [-0.083, +0.043]).
FDR: p 0.6598, BH q - over 268 tests (every formation ever tested, the untested at p = 1).
Detected on 184 bars of 42502; 144 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 149 trades, E -0.161R, 90% CI [-0.351, +0.030], PF 0.78, total -23.9R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| EURUSD@H4 | 58 | -11.5 | 0.736 | 0 | ok |
| USDJPY@H4 | 91 | -12.4 | 0.811 | 0 | ok |

_Run time 43 s._
