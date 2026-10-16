# session_extreme_depth_fade · REJECTED

Shallow session extreme fades (depth-gated) (reversal). Claim: with the detected side, 0.15 ATR within 60 bars.
Tracks: NAS100, US500, GER40 × M15. Tested 2026-10-16, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.00 R, 90% CI top +0.03 < 0.1; as a trade -0.12R after costs on 459

**Claim warning:** horizon 60 bars is 60 bars of the M15 ATR on M15 (> 50): a higher timeframe, a daily ATR or a shorter horizon.

**Claim warning:** random bars reach the 0.15-ATR target first 86% of the time (> 60%): a wider target makes it a real claim.

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.15 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 421 | 378 | +0.001 | [-0.032, +0.034] | 0.9715 |
| high | 134 | 121 | +0.008 | [-0.048, +0.065] | 0.8054 |
| low | 152 | 141 | +0.018 | [-0.035, +0.072] | 0.5677 |
| mid | 135 | 126 | -0.027 | [-0.088, +0.034] | 0.4647 |
| long | 214 | 189 | +0.024 | [-0.018, +0.067] | 0.3460 |
| short | 207 | 191 | -0.024 | [-0.074, +0.027] | 0.4374 |
| 1st half | 210 | 191 | +0.017 | [-0.030, +0.063] | 0.5572 |
| 2nd half | 211 | 187 | -0.015 | [-0.062, +0.032] | 0.5968 |
| GER40@M15 | 204 | 204 | -0.014 | [-0.062, +0.034] | 0.6264 |
| NAS100@M15 | 105 | 105 | +0.035 | [-0.025, +0.094] | 0.3398 |
| US500@M15 | 112 | 112 | -0.004 | [-0.069, +0.061] | 0.9164 |

Target before stop: 86% of events vs 86% baseline (excess +0.000, 90% CI [-0.029, +0.029]).
FDR: p 0.9715, BH q 1.0000 over 573 tests (every formation ever tested, the untested at p = 1).
Detected on 466 bars of 773470; 421 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 0.15 ATR, closed at the horizon), after costs: 459 trades, E -0.125R, 90% CI [-0.160, -0.090], PF 0.36, total -57.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M15 | 120 | -6.5 | 0.568 | 0 | ok |
| US500@M15 | 113 | -23.0 | 0.192 | 4 | ok |
| GER40@M15 | 226 | -27.9 | 0.387 | 1 | ok |

_Run time 21 s._
