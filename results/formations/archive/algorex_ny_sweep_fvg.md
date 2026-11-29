# algorex_ny_sweep_fvg · REJECTED

New York liquidity raid then fair-value gap (continuation). Claim: with the detected side, 1.0 ATR within 12 bars.
Tracks: NAS100 × M5. Tested 2026-11-10, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.05 R, 90% CI top +0.09 < 0.1; as a trade -0.11R after costs on 3045

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1705 | 1187 | +0.047 | [+0.009, +0.085] | 0.0415 |
| high | 576 | 440 | +0.073 | [+0.006, +0.140] | 0.0748 |
| low | 620 | 469 | +0.005 | [-0.058, +0.069] | 0.8862 |
| mid | 509 | 426 | +0.069 | [-0.001, +0.139] | 0.1038 |
| long | 957 | 658 | +0.039 | [-0.011, +0.090] | 0.2016 |
| short | 748 | 529 | +0.057 | [-0.001, +0.114] | 0.1034 |
| 1st half | 852 | 597 | +0.062 | [+0.008, +0.116] | 0.0591 |
| 2nd half | 853 | 591 | +0.032 | [-0.021, +0.086] | 0.3207 |
| NAS100@M5 | 1705 | 1187 | +0.047 | [+0.009, +0.085] | 0.0415 |

Target before stop: 52% of events vs 49% baseline (excess +0.024, 90% CI [+0.005, +0.043]).
FDR: p 0.0415, BH q 0.2696 over 672 tests (every formation ever tested, the untested at p = 1).
Detected on 3954 bars of 778021; 1705 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 3045 trades, E -0.108R, 90% CI [-0.136, -0.080], PF 0.79, total -328.2R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M5 | 3045 | -328.2 | 0.791 | 1 | ok |

_Run time 20 s._
