# small_gap_fill_ny_open · REJECTED

Small opening gap fill (NY session) (reversal). Claim: with the detected side, 0.5 ATR within 26 bars.
Tracks: NAS100, US500 × M15. Tested 2026-11-09, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: doesn't pay: excess +0.04 R (q 0.754), but as a trade -0.18R after costs, 90% CI top -0.11 < 0 on 297

**Claim warning:** random bars reach the 0.5-ATR target first 66% of the time (> 60%): a wider target makes it a real claim.

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 273 | 252 | +0.039 | [-0.032, +0.110] | 0.3686 |
| high | 94 | 86 | +0.016 | [-0.114, +0.145] | 0.8408 |
| low | 82 | 81 | +0.067 | [-0.061, +0.196] | 0.3845 |
| mid | 97 | 94 | +0.037 | [-0.079, +0.153] | 0.5968 |
| long | 140 | 135 | +0.121 | [+0.033, +0.210] | 0.0253 |
| short | 133 | 124 | -0.048 | [-0.157, +0.061] | 0.4658 |
| 1st half | 136 | 127 | +0.109 | [+0.014, +0.203] | 0.0582 |
| 2nd half | 137 | 125 | -0.031 | [-0.137, +0.075] | 0.6328 |
| NAS100@M15 | 147 | 147 | +0.067 | [-0.026, +0.160] | 0.2357 |
| US500@M15 | 126 | 126 | +0.006 | [-0.098, +0.110] | 0.9256 |

Target before stop: 69% of events vs 66% baseline (excess +0.026, 90% CI [-0.022, +0.073]).
FDR: p 0.3686, BH q 0.7540 over 669 tests (every formation ever tested, the untested at p = 1).
Detected on 298 bars of 518793; 273 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 0.5 ATR, closed at the horizon), after costs: 297 trades, E -0.182R, 90% CI [-0.250, -0.114], PF 0.54, total -54.0R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M15 | 156 | -13.1 | 0.757 | 0 | ok |
| US500@M15 | 141 | -40.9 | 0.348 | 0 | ok |

_Run time 11 s._
