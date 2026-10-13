# herd_euphoria_streak · REJECTED

Seven rising days in a row are followed by a pullback (reversal). Claim: with the detected side, 0.5 ATR within 5d.
Tracks: NAS100, US500, GER40, XAUUSD, XAGUSD, XTIUSD, EURUSD, GBPUSD, USDJPY, AUDUSD, USDCAD × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.02 R, 90% CI top +0.09 < 0.1; as a trade -0.09R after costs on 162

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 118 | 104 | -0.017 | [-0.124, +0.091] | 0.7976 |
| high | 32 | 30 | +0.054 | [-0.142, +0.249] | 0.6458 |
| low | 59 | 52 | -0.076 | [-0.232, +0.080] | 0.4187 |
| mid | 27 | 26 | +0.030 | [-0.194, +0.254] | 0.8224 |
| short | 118 | 104 | -0.017 | [-0.124, +0.091] | 0.7976 |
| 1st half | 59 | 50 | +0.062 | [-0.097, +0.222] | 0.5145 |
| 2nd half | 59 | 54 | -0.096 | [-0.240, +0.049] | 0.2724 |
| AUDUSD@H4 | 10 | 10 | -0.103 | [-0.509, +0.304] | 0.6549 |
| EURUSD@H4 | 5 | 5 | -0.444 | [-1.010, +0.122] | 0.1694 |
| GBPUSD@H4 | 8 | 8 | -0.107 | [-0.563, +0.349] | 0.6703 |
| GER40@H4 | 16 | 16 | +0.116 | [-0.145, +0.377] | 0.4470 |
| NAS100@H4 | 15 | 15 | +0.185 | [-0.111, +0.481] | 0.2899 |
| US500@H4 | 19 | 19 | +0.007 | [-0.276, +0.291] | 0.9650 |
| USDCAD@H4 | 7 | 7 | -0.482 | [-0.961, -0.004] | 0.0978 |
| USDJPY@H4 | 12 | 12 | +0.025 | [-0.350, +0.400] | 0.9070 |
| XAGUSD@H4 | 5 | 5 | +0.342 | [-0.128, +0.812] | 0.1959 |
| XAUUSD@H4 | 12 | 12 | -0.313 | [-0.714, +0.087] | 0.1879 |
| XTIUSD@H4 | 9 | 9 | +0.278 | [-0.056, +0.611] | 0.1600 |

Target before stop: 53% of events vs 57% baseline (excess -0.036, 90% CI [-0.116, +0.044]).
FDR: p 0.7976, BH q 1.0000 over 486 tests (every formation ever tested, the untested at p = 1).
Detected on 231 bars of 185093; 118 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 0.5 ATR, closed at the horizon), after costs: 162 trades, E -0.089R, 90% CI [-0.180, +0.001], PF 0.74, total -14.5R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@H4 | 19 | +2.0 | 1.458 | 0 | ok |
| US500@H4 | 26 | -4.2 | 0.62 | 0 | ok |
| GER40@H4 | 20 | +1.8 | 1.507 | 0 | ok |
| XAUUSD@H4 | 19 | -4.3 | 0.53 | 2 | ok |
| XAGUSD@H4 | 5 | -0.9 | 0.575 | 0 | ok |
| XTIUSD@H4 | 11 | +1.7 | 1.739 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| EURUSD@H4 | 6 | -1.0 | 0.585 | 1 | ok |
| GBPUSD@H4 | 13 | -1.3 | 0.669 | 0 | ok |
| USDJPY@H4 | 17 | -1.3 | 0.786 | 0 | ok |
| AUDUSD@H4 | 16 | -2.8 | 0.541 | 0 | ok |
| USDCAD@H4 | 10 | -4.1 | 0.218 | 0 | ok |

_Run time 47 s._
