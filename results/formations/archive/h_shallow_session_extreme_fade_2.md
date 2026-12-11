# h_shallow_session_extreme_fade_2 · REJECTED

Shallow session extreme fade (reversal). Claim: with the detected side, 0.5 ATR within 20 bars.
Tracks: NAS100, US500 × M5, M15. Tested 2026-11-07, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: doesn't pay: excess +0.03 R (q 0.885), but as a trade -0.14R after costs, 90% CI top -0.07 < 0 on 272

**Claim warning:** random bars reach the 0.5-ATR target first 66% of the time (> 60%): a wider target makes it a real claim.

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 272 | 215 | +0.032 | [-0.047, +0.110] | 0.5057 |
| high | 123 | 98 | -0.042 | [-0.166, +0.083] | 0.5805 |
| low | 78 | 63 | +0.124 | [-0.012, +0.260] | 0.1329 |
| mid | 71 | 63 | +0.057 | [-0.088, +0.201] | 0.5130 |
| long | 142 | 118 | +0.035 | [-0.071, +0.141] | 0.5861 |
| short | 130 | 98 | +0.028 | [-0.090, +0.146] | 0.6951 |
| 1st half | 136 | 108 | +0.087 | [-0.013, +0.188] | 0.1513 |
| 2nd half | 136 | 108 | -0.024 | [-0.142, +0.093] | 0.7331 |
| NAS100@M15 | 51 | 51 | +0.034 | [-0.131, +0.199] | 0.7331 |
| NAS100@M5 | 78 | 78 | +0.104 | [-0.022, +0.231] | 0.1729 |
| US500@M15 | 62 | 62 | +0.018 | [-0.133, +0.169] | 0.8459 |
| US500@M5 | 81 | 81 | -0.029 | [-0.162, +0.104] | 0.7163 |

Target before stop: 68% of events vs 66% baseline (excess +0.020, 90% CI [-0.032, +0.072]).
FDR: p 0.5057, BH q 0.8853 over 653 tests (every formation ever tested, the untested at p = 1).
Detected on 273 bars of 2062781; 272 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 0.5 ATR, closed at the horizon), after costs: 272 trades, E -0.145R, 90% CI [-0.220, -0.069], PF 0.61, total -39.4R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M5 | 78 | -4.0 | 0.839 | 0 | ok |
| NAS100@M15 | 51 | -4.5 | 0.754 | 0 | ok |
| US500@M5 | 81 | -21.5 | 0.395 | 1 | ok |
| US500@M15 | 62 | -9.4 | 0.592 | 0 | ok |

_Run time 31 s._
