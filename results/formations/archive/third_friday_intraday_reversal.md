# third_friday_intraday_reversal · REJECTED

Third-Friday options-expiry intraday reversal (reversal). Claim: with the detected side, 0.5 ATR within 25 bars.
Tracks: US500, NAS100 × M15. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: doesn't pay: excess +0.07 R (q 0.598), but as a trade -0.13R after costs, 90% CI top -0.04 < 0 on 234

**Claim warning:** random bars reach the 0.5-ATR target first 65% of the time (> 60%): a wider target makes it a real claim.

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 234 | 117 | +0.074 | [-0.013, +0.161] | 0.1613 |
| high | 97 | 57 | -0.049 | [-0.189, +0.090] | 0.5580 |
| low | 59 | 36 | +0.155 | [-0.020, +0.330] | 0.1424 |
| mid | 78 | 54 | +0.166 | [+0.037, +0.295] | 0.0362 |
| short | 234 | 117 | +0.074 | [-0.013, +0.161] | 0.1613 |
| 1st half | 116 | 58 | -0.045 | [-0.178, +0.087] | 0.5699 |
| 2nd half | 118 | 59 | +0.192 | [+0.081, +0.302] | 0.0055 |
| NAS100@M15 | 117 | 117 | +0.043 | [-0.065, +0.150] | 0.5096 |
| US500@M15 | 117 | 117 | +0.105 | [+0.001, +0.210] | 0.0974 |

Target before stop: 70% of events vs 65% baseline (excess +0.049, 90% CI [-0.009, +0.107]).
FDR: p 0.1613, BH q 0.5982 over 523 tests (every formation ever tested, the untested at p = 1).
Detected on 234 bars of 518815; 234 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 0.5 ATR, closed at the horizon), after costs: 234 trades, E -0.135R, 90% CI [-0.230, -0.039], PF 0.66, total -31.5R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| US500@M15 | 117 | -20.7 | 0.587 | 0 | ok |
| NAS100@M15 | 117 | -10.8 | 0.746 | 0 | ok |

_Run time 17 s._
