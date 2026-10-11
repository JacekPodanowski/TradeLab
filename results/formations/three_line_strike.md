# three_line_strike · REJECTED

Three-Line Strike reversal (reversal). Claim: with the detected side, 1.0 ATR within 10 bars.
Tracks: XAUUSD, NAS100, EURUSD, BTCUSD × H1, H4. Tested 2026-10-11, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: edge +0.09 R (q 0.008) doesn't pay: -0.03R after costs

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1488 | 1134 | +0.091 | [+0.049, +0.134] | 0.0004 |
| high | 508 | 426 | +0.091 | [+0.018, +0.165] | 0.0417 |
| low | 551 | 490 | +0.112 | [+0.043, +0.181] | 0.0080 |
| mid | 429 | 389 | +0.065 | [-0.012, +0.143] | 0.1655 |
| long | 702 | 615 | +0.128 | [+0.067, +0.190] | 0.0006 |
| short | 786 | 677 | +0.058 | [-0.002, +0.119] | 0.1115 |
| 1st half | 744 | 573 | +0.116 | [+0.054, +0.177] | 0.0020 |
| 2nd half | 744 | 561 | +0.067 | [+0.007, +0.127] | 0.0649 |
| BTCUSD@H1 | 241 | 237 | +0.006 | [-0.100, +0.113] | 0.9215 |
| BTCUSD@H4 | 64 | 64 | +0.139 | [-0.064, +0.343] | 0.2577 |
| EURUSD@H1 | 321 | 314 | +0.130 | [+0.039, +0.220] | 0.0186 |
| EURUSD@H4 | 74 | 74 | +0.232 | [+0.048, +0.416] | 0.0394 |
| NAS100@H1 | 345 | 337 | +0.153 | [+0.065, +0.241] | 0.0044 |
| NAS100@H4 | 91 | 90 | -0.049 | [-0.222, +0.124] | 0.6377 |
| XAUUSD@H1 | 292 | 283 | +0.046 | [-0.048, +0.140] | 0.4208 |
| XAUUSD@H4 | 60 | 60 | +0.084 | [-0.132, +0.301] | 0.5179 |

Target before stop: 53% of events vs 48% baseline (excess +0.049, 90% CI [+0.028, +0.071]).
FDR: p 0.0004, BH q 0.0076 over 223 tests (every formation ever tested, the untested at p = 1).
Detected on 1514 bars of 326408; 1488 events after the no-overlap rule.

## Mini-backtest

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 1555 trades, E -0.029R, 90% CI [-0.070, +0.012], PF 0.94, total -45.1R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 296 | -8.2 | 0.944 | 2 | ok |
| XAUUSD@H4 | 74 | +4.8 | 1.145 | 0 | ok |
| NAS100@H1 | 349 | +15.5 | 1.099 | 0 | ok |
| NAS100@H4 | 109 | -11.2 | 0.809 | 0 | ok |
| EURUSD@H1 | 327 | +1.9 | 1.012 | 1 | ok |
| EURUSD@H4 | 89 | +14.7 | 1.404 | 0 | ok |
| BTCUSD@H1 | 247 | -57.9 | 0.607 | 5 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H4 | 64 | -4.8 | 0.854 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |

_Run time 27 s._
