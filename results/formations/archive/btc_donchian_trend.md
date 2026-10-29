# btc_donchian_trend · REJECTED

BTCUSD H4 Donchian trend (10-bar close breakout, 55-bar midline filter) (breakout). Claim: with the detected side, 1.0 ATR within 20 bars.
Tracks: BTCUSD × H4. Tested 2026-10-28, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.04 R, 90% CI top +0.10 < 0.1; as a trade -0.08R after costs on 2176

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 748 | 731 | +0.036 | [-0.027, +0.098] | 0.3471 |
| high | 265 | 259 | -0.101 | [-0.203, +0.001] | 0.1045 |
| low | 313 | 307 | +0.118 | [+0.021, +0.216] | 0.0466 |
| mid | 170 | 165 | +0.095 | [-0.036, +0.227] | 0.2307 |
| long | 398 | 398 | +0.040 | [-0.045, +0.125] | 0.4372 |
| short | 350 | 350 | +0.030 | [-0.060, +0.121] | 0.5819 |
| 1st half | 374 | 368 | +0.052 | [-0.038, +0.142] | 0.3396 |
| 2nd half | 374 | 363 | +0.019 | [-0.067, +0.105] | 0.7183 |
| BTCUSD@H4 | 748 | 731 | +0.036 | [-0.027, +0.098] | 0.3471 |

Target before stop: 51% of events vs 50% baseline (excess +0.016, 90% CI [-0.015, +0.046]).
FDR: p 0.3471, BH q 0.7497 over 616 tests (every formation ever tested, the untested at p = 1).
Detected on 3498 bars of 15282; 748 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 2176 trades, E -0.078R, 90% CI [-0.115, -0.041], PF 0.85, total -169.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| BTCUSD@H4 | 2176 | -169.8 | 0.851 | 1 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |

_Run time 7 s._
