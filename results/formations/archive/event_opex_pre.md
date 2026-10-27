# event_opex_pre · REJECTED

The drift into the monthly option expiry (timing). Claim: with the detected side, 2.0 ATR within 23h.
Tracks: US500, NAS100 × H1. Tested 2026-10-27, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.19 R, 90% CI top +0.00 < 0.1; as a trade -0.35R after costs on 236

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 236 | 118 | -0.186 | [-0.375, +0.003] | 0.1059 |
| high | 96 | 55 | -0.299 | [-0.576, -0.022] | 0.0765 |
| low | 72 | 43 | -0.232 | [-0.568, +0.103] | 0.2511 |
| mid | 68 | 46 | +0.023 | [-0.315, +0.361] | 0.9081 |
| long | 236 | 118 | -0.186 | [-0.375, +0.003] | 0.1059 |
| 1st half | 118 | 59 | -0.092 | [-0.376, +0.192] | 0.5904 |
| 2nd half | 118 | 59 | -0.280 | [-0.534, -0.025] | 0.0717 |
| NAS100@H1 | 118 | 118 | -0.232 | [-0.434, -0.029] | 0.0601 |
| US500@H1 | 118 | 118 | -0.140 | [-0.348, +0.069] | 0.2683 |

Target before stop: 27% of events vs 28% baseline (excess -0.010, 90% CI [-0.071, +0.052]).
FDR: p 0.1059, BH q 0.4526 over 611 tests (every formation ever tested, the untested at p = 1).
Detected on 236 bars of 131140; 236 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 236 trades, E -0.355R, 90% CI [-0.524, -0.185], PF 0.56, total -83.7R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| US500@H1 | 118 | -41.7 | 0.555 | 0 | ok |
| NAS100@H1 | 118 | -42.0 | 0.555 | 0 | ok |

_Run time 17 s._
