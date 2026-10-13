# disc_usdcad_h4_252699_down01 · REJECTED

A steady rise of 1.9 ATR over 12 bars, before a 2-ATR move down within 6 bars (USDCAD H4) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: USDCAD × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.02 R, 90% CI top +0.05 < 0.1; as a trade -0.11R after costs on 1683

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 941 | 941 | -0.017 | [-0.082, +0.047] | 0.6578 |
| high | 265 | 265 | -0.057 | [-0.179, +0.064] | 0.4351 |
| low | 400 | 400 | -0.045 | [-0.145, +0.056] | 0.4639 |
| mid | 276 | 276 | +0.060 | [-0.060, +0.180] | 0.4069 |
| short | 941 | 941 | -0.017 | [-0.082, +0.047] | 0.6578 |
| 1st half | 470 | 470 | +0.026 | [-0.067, +0.120] | 0.6443 |
| 2nd half | 471 | 471 | -0.061 | [-0.151, +0.029] | 0.2663 |
| USDCAD@H4 | 941 | 941 | -0.017 | [-0.082, +0.047] | 0.6578 |

Target before stop: 18% of events vs 18% baseline (excess +0.000, 90% CI [-0.020, +0.021]).
FDR: p 0.6578, BH q - over 469 tests (every formation ever tested, the untested at p = 1).
Detected on 3955 bars of 17258; 941 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1683 trades, E -0.108R, 90% CI [-0.157, -0.058], PF 0.82, total -181.0R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| USDCAD@H4 | 1683 | -181.0 | 0.82 | 1 | ok |

_Run time 6 s._
