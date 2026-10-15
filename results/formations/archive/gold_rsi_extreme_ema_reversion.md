# gold_rsi_extreme_ema_reversion · REJECTED

Gold RSI(14) extreme reverts to EMA20 (reversal). Claim: with the detected side, 0.5 ATR within 3 bars.
Tracks: XAUUSD × H1. Tested 2026-10-15, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.02 R, 90% CI top +0.06 < 0.1; as a trade -0.06R after costs on 956

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 880 | 712 | +0.018 | [-0.019, +0.056] | 0.4206 |
| high | 404 | 334 | -0.018 | [-0.074, +0.039] | 0.6072 |
| low | 214 | 177 | +0.053 | [-0.022, +0.127] | 0.2431 |
| mid | 262 | 234 | +0.046 | [-0.024, +0.115] | 0.2776 |
| long | 350 | 294 | +0.024 | [-0.036, +0.083] | 0.5142 |
| short | 530 | 419 | +0.015 | [-0.034, +0.064] | 0.6122 |
| 1st half | 440 | 357 | +0.006 | [-0.048, +0.060] | 0.8607 |
| 2nd half | 440 | 355 | +0.031 | [-0.022, +0.084] | 0.3314 |
| XAUUSD@H1 | 880 | 712 | +0.018 | [-0.019, +0.056] | 0.4206 |

Target before stop: 63% of events vs 57% baseline (excess +0.062, 90% CI [+0.036, +0.089]).
FDR: p 0.4206, BH q 0.8473 over 554 tests (every formation ever tested, the untested at p = 1).
Detected on 967 bars of 65510; 880 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 0.5 ATR, closed at the horizon), after costs: 956 trades, E -0.061R, 90% CI [-0.098, -0.023], PF 0.82, total -58.1R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 956 | -58.1 | 0.822 | 5 | ok |

_Run time 5 s._
