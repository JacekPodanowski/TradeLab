# btc_20d_momentum · NEEDS_MORE_DATA

Bitcoin's 4-week trend continues for two more weeks (continuation). Claim: with the detected side, 1.0 ATR within 8d.
Tracks: BTCUSD × H4. Tested 2026-10-06, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.08 R, q 0.451; as a trade -0.08R after costs on 365

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 260 | 260 | +0.080 | [-0.016, +0.177] | 0.1718 |
| high | 97 | 97 | +0.018 | [-0.144, +0.181] | 0.8524 |
| low | 110 | 110 | +0.153 | [+0.006, +0.299] | 0.0873 |
| mid | 53 | 53 | +0.044 | [-0.177, +0.265] | 0.7377 |
| long | 133 | 133 | +0.081 | [-0.059, +0.220] | 0.3403 |
| short | 127 | 127 | +0.080 | [-0.056, +0.216] | 0.3294 |
| 1st half | 130 | 130 | +0.016 | [-0.123, +0.155] | 0.8486 |
| 2nd half | 130 | 130 | +0.145 | [+0.009, +0.281] | 0.0798 |
| BTCUSD@H4 | 260 | 260 | +0.080 | [-0.016, +0.177] | 0.1718 |

Target before stop: 47% of events vs 45% baseline (excess +0.017, 90% CI [-0.034, +0.068]).
FDR: p 0.1718, BH q 0.4512 over 117 tests (every formation ever tested, the untested at p = 1).
Detected on 449 bars of 15282; 260 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 365 trades, E -0.076R, 90% CI [-0.201, +0.049], PF 0.85, total -27.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| BTCUSD@H4 | 365 | -27.8 | 0.851 | 32 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |

_Run time 15 s._
