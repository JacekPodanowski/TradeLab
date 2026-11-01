# xauusd_monday_gap_fill · REJECTED

XAUUSD Monday gap fill (reversal). Claim: with the detected side, 0.25 ATR within 24 bars.
Tracks: XAUUSD × M30, H1. Tested 2026-11-01, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.04 < 0.1; as a trade -0.08R after costs on 750

**Claim warning:** random bars reach the 0.25-ATR target first 79% of the time (> 60%): a wider target makes it a real claim.

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.25 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 750 | 451 | +0.007 | [-0.029, +0.044] | 0.7448 |
| high | 353 | 219 | +0.011 | [-0.042, +0.064] | 0.7404 |
| low | 177 | 124 | +0.022 | [-0.049, +0.093] | 0.6128 |
| mid | 220 | 160 | -0.010 | [-0.073, +0.053] | 0.7963 |
| long | 349 | 219 | -0.037 | [-0.095, +0.020] | 0.2842 |
| short | 401 | 247 | +0.046 | [-0.001, +0.093] | 0.1047 |
| 1st half | 374 | 223 | +0.028 | [-0.023, +0.078] | 0.3660 |
| 2nd half | 376 | 228 | -0.013 | [-0.066, +0.040] | 0.6818 |
| XAUUSD@H1 | 332 | 332 | +0.016 | [-0.029, +0.060] | 0.5683 |
| XAUUSD@M30 | 418 | 418 | +0.001 | [-0.040, +0.041] | 0.9796 |

Target before stop: 80% of events vs 79% baseline (excess +0.006, 90% CI [-0.024, +0.035]).
FDR: p 0.7448, BH q 0.9967 over 629 tests (every formation ever tested, the untested at p = 1).
Detected on 750 bars of 196410; 750 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 0.25 ATR, closed at the horizon), after costs: 750 trades, E -0.076R, 90% CI [-0.113, -0.038], PF 0.66, total -56.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M30 | 418 | -36.9 | 0.614 | 0 | ok |
| XAUUSD@H1 | 332 | -19.9 | 0.727 | 0 | ok |

_Run time 11 s._
