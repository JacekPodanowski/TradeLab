# trend_consensus_flip · REJECTED

The 3-, 6- and 12-month returns come to agree (the trend books' flows land) (continuation). Claim: with the detected side, 1.0 ATR within 8d.
Tracks: NAS100, XAUUSD, XTIUSD, EURUSD, GBPUSD, USDJPY, AUDUSD, GER40, US500, USDCAD, XAGUSD × H4. Tested 2026-10-17, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.07 < 0.1; as a trade -0.02R after costs on 863

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 767 | 664 | +0.013 | [-0.047, +0.073] | 0.7273 |
| high | 217 | 191 | +0.038 | [-0.073, +0.150] | 0.5726 |
| low | 375 | 349 | -0.033 | [-0.120, +0.053] | 0.5259 |
| mid | 175 | 169 | +0.080 | [-0.039, +0.198] | 0.2677 |
| long | 458 | 420 | -0.025 | [-0.102, +0.052] | 0.5908 |
| short | 309 | 285 | +0.069 | [-0.025, +0.163] | 0.2267 |
| 1st half | 383 | 335 | +0.014 | [-0.070, +0.098] | 0.7840 |
| 2nd half | 384 | 329 | +0.011 | [-0.074, +0.097] | 0.8266 |
| AUDUSD@H4 | 78 | 78 | +0.133 | [-0.051, +0.317] | 0.2319 |
| EURUSD@H4 | 85 | 85 | +0.055 | [-0.132, +0.241] | 0.6262 |
| GBPUSD@H4 | 70 | 70 | -0.005 | [-0.202, +0.192] | 0.9641 |
| GER40@H4 | 56 | 56 | +0.035 | [-0.181, +0.252] | 0.7858 |
| NAS100@H4 | 49 | 49 | +0.111 | [-0.113, +0.334] | 0.4103 |
| US500@H4 | 55 | 55 | -0.116 | [-0.329, +0.097] | 0.3647 |
| USDCAD@H4 | 91 | 91 | +0.030 | [-0.139, +0.198] | 0.7703 |
| USDJPY@H4 | 76 | 76 | +0.022 | [-0.161, +0.205] | 0.8422 |
| XAGUSD@H4 | 89 | 89 | -0.046 | [-0.216, +0.124] | 0.6544 |
| XAUUSD@H4 | 51 | 51 | -0.190 | [-0.409, +0.030] | 0.1532 |
| XTIUSD@H4 | 67 | 67 | +0.052 | [-0.142, +0.246] | 0.6548 |

Target before stop: 47% of events vs 46% baseline (excess +0.016, 90% CI [-0.015, +0.047]).
FDR: p 0.7273, BH q 0.9948 over 585 tests (every formation ever tested, the untested at p = 1).
Detected on 1065 bars of 209663; 767 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 863 trades, E -0.016R, 90% CI [-0.072, +0.040], PF 0.97, total -14.1R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@H4 | 54 | +4.0 | 1.179 | 1 | ok |
| XAUUSD@H4 | 64 | -6.3 | 0.8 | 0 | ok |
| XTIUSD@H4 | 81 | -3.5 | 0.908 | 1 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| EURUSD@H4 | 90 | +5.9 | 1.143 | 0 | ok |
| GBPUSD@H4 | 71 | +1.9 | 1.057 | 0 | ok |
| USDJPY@H4 | 91 | +5.3 | 1.138 | 0 | ok |
| AUDUSD@H4 | 84 | +7.5 | 1.203 | 0 | ok |
| GER40@H4 | 60 | +3.6 | 1.137 | 1 | ok |
| US500@H4 | 60 | -11.7 | 0.629 | 0 | ok |
| USDCAD@H4 | 105 | +9.9 | 1.213 | 0 | ok |
| XAGUSD@H4 | 103 | -30.8 | 0.467 | 0 | ok |

_Run time 247 s._
