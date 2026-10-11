# adr_exhaustion_reversal · REJECTED

ADR-exhaustion intraday reversal (reversal). Claim: against the detected side, 1.0 ATR within 10 bars.
Tracks: XAUUSD, NAS100, US500, GBPUSD, EURUSD, USDJPY, XTIUSD, BTCUSD × M15, H1. Tested 2026-10-11, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.03 R, 90% CI top +0.05 < 0.1; as a trade -0.13R after costs on 10303

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 7954 | 1623 | +0.029 | [+0.007, +0.051] | 0.0277 |
| high | 6627 | 1440 | +0.022 | [-0.002, +0.046] | 0.1273 |
| low | 276 | 204 | +0.163 | [+0.062, +0.264] | 0.0085 |
| mid | 1051 | 623 | +0.039 | [-0.013, +0.091] | 0.2147 |
| long | 3999 | 1198 | +0.032 | [-0.000, +0.064] | 0.1003 |
| short | 3955 | 1251 | +0.027 | [-0.001, +0.054] | 0.1178 |
| 1st half | 3977 | 834 | +0.056 | [+0.026, +0.086] | 0.0023 |
| 2nd half | 3977 | 789 | +0.003 | [-0.029, +0.034] | 0.8921 |
| BTCUSD@H1 | 387 | 364 | +0.015 | [-0.066, +0.097] | 0.7580 |
| BTCUSD@M15 | 966 | 504 | +0.043 | [-0.009, +0.095] | 0.1729 |
| EURUSD@H1 | 274 | 264 | +0.143 | [+0.047, +0.240] | 0.0147 |
| EURUSD@M15 | 645 | 404 | +0.073 | [+0.011, +0.135] | 0.0523 |
| GBPUSD@H1 | 262 | 256 | +0.054 | [-0.041, +0.149] | 0.3514 |
| GBPUSD@M15 | 651 | 390 | +0.073 | [+0.009, +0.138] | 0.0614 |
| NAS100@H1 | 323 | 316 | -0.091 | [-0.177, -0.004] | 0.0851 |
| NAS100@M15 | 649 | 427 | +0.049 | [-0.016, +0.114] | 0.2167 |
| US500@H1 | 333 | 317 | -0.049 | [-0.136, +0.039] | 0.3588 |
| US500@M15 | 672 | 428 | +0.004 | [-0.057, +0.066] | 0.9115 |
| USDJPY@H1 | 320 | 303 | -0.054 | [-0.150, +0.041] | 0.3489 |
| USDJPY@M15 | 806 | 421 | +0.050 | [-0.009, +0.108] | 0.1617 |
| XAUUSD@H1 | 304 | 297 | -0.052 | [-0.147, +0.042] | 0.3589 |
| XAUUSD@M15 | 647 | 421 | +0.038 | [-0.028, +0.104] | 0.3371 |
| XTIUSD@H1 | 228 | 225 | -0.049 | [-0.152, +0.055] | 0.4388 |
| XTIUSD@M15 | 487 | 332 | +0.057 | [-0.015, +0.129] | 0.1887 |

Target before stop: 46% of events vs 44% baseline (excess +0.027, 90% CI [+0.016, +0.038]).
FDR: p 0.0277, BH q 0.1604 over 226 tests (every formation ever tested, the untested at p = 1).
Detected on 11199 bars of 2564924; 7954 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 10303 trades, E -0.129R, 90% CI [-0.149, -0.108], PF 0.76, total -1325.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M15 | 859 | -81.3 | 0.817 | 7 | ok |
| XAUUSD@H1 | 364 | -56.3 | 0.723 | 2 | ok |
| NAS100@M15 | 888 | -95.1 | 0.788 | 4 | ok |
| NAS100@H1 | 386 | -61.0 | 0.704 | 1 | ok |
| US500@M15 | 927 | -183.4 | 0.644 | 10 | ok |
| US500@H1 | 401 | -65.8 | 0.692 | 5 | ok |
| GBPUSD@M15 | 846 | -26.4 | 0.934 | 1 | ok |
| GBPUSD@H1 | 318 | -14.9 | 0.9 | 0 | ok |
| EURUSD@M15 | 835 | -44.7 | 0.887 | 2 | ok |
| EURUSD@H1 | 338 | +22.1 | 1.157 | 2 | ok |
| USDJPY@M15 | 1069 | -167.3 | 0.712 | 2 | ok |
| USDJPY@H1 | 398 | -51.0 | 0.769 | 1 | ok |
| XTIUSD@M15 | 661 | -82.7 | 0.76 | 2 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H1 | 269 | -69.1 | 0.571 | 2 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| BTCUSD@M15 | 1264 | -278.2 | 0.623 | 16 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H1 | 480 | -70.3 | 0.733 | 7 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |

_Run time 110 s._
