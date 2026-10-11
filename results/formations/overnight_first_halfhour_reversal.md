# overnight_first_halfhour_reversal · REJECTED

Overnight-to-first-half-hour reversal (reversal). Claim: with the detected side, 0.5 ATR within 1 bars.
Tracks: NAS100, US500 × M30. Tested 2026-10-11, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.03 < 0.1; as a trade -0.16R after costs on 4811

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 4820 | 2535 | +0.010 | [-0.010, +0.030] | 0.4002 |
| high | 1649 | 953 | +0.007 | [-0.027, +0.041] | 0.7276 |
| low | 1700 | 1017 | -0.001 | [-0.033, +0.031] | 0.9713 |
| mid | 1471 | 955 | +0.026 | [-0.008, +0.059] | 0.2090 |
| long | 2108 | 1184 | +0.036 | [+0.006, +0.065] | 0.0440 |
| short | 2712 | 1488 | -0.010 | [-0.037, +0.017] | 0.5492 |
| 1st half | 2410 | 1267 | +0.015 | [-0.012, +0.043] | 0.3597 |
| 2nd half | 2410 | 1268 | +0.005 | [-0.023, +0.032] | 0.7836 |
| NAS100@M30 | 2418 | 2418 | -0.007 | [-0.030, +0.017] | 0.6418 |
| US500@M30 | 2402 | 2402 | +0.027 | [+0.004, +0.050] | 0.0579 |

Target before stop: 67% of events vs 57% baseline (excess +0.100, 90% CI [+0.086, +0.113]).
FDR: p 0.4002, BH q 0.7705 over 224 tests (every formation ever tested, the untested at p = 1).
Detected on 4820 bars of 261451; 4820 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 0.5 ATR, closed at the horizon), after costs: 4811 trades, E -0.159R, 90% CI [-0.178, -0.139], PF 0.60, total -763.4R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M30 | 2415 | -311.8 | 0.664 | 3 | ok |
| US500@M30 | 2396 | -451.6 | 0.536 | 6 | ok |

_Run time 11 s._
