# raschke_ema_pullback_bounce · REJECTED

Strong-trend pullback to the 20-EMA bounces (continuation). Claim: with the detected side, 1.0 ATR within 5 bars.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, XTIUSD × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.02 R, 90% CI top +0.06 < 0.1; as a trade -0.07R after costs on 616

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 457 | 381 | -0.017 | [-0.096, +0.062] | 0.7248 |
| high | 169 | 152 | +0.011 | [-0.110, +0.132] | 0.8821 |
| low | 177 | 162 | -0.036 | [-0.167, +0.094] | 0.6454 |
| mid | 111 | 106 | -0.028 | [-0.182, +0.126] | 0.7618 |
| long | 457 | 381 | -0.017 | [-0.096, +0.062] | 0.7248 |
| 1st half | 228 | 188 | +0.009 | [-0.107, +0.124] | 0.8995 |
| 2nd half | 229 | 193 | -0.042 | [-0.152, +0.067] | 0.5202 |
| EURUSD@H4 | 110 | 110 | -0.039 | [-0.188, +0.109] | 0.6615 |
| GBPUSD@H4 | 93 | 93 | +0.090 | [-0.078, +0.257] | 0.3745 |
| NAS100@H4 | 78 | 78 | -0.051 | [-0.232, +0.130] | 0.6394 |
| XAUUSD@H4 | 101 | 101 | -0.041 | [-0.192, +0.110] | 0.6531 |
| XTIUSD@H4 | 75 | 75 | -0.048 | [-0.231, +0.134] | 0.6608 |

Target before stop: 43% of events vs 43% baseline (excess +0.000, 90% CI [-0.041, +0.041]).
FDR: p 0.7248, BH q 1.0000 over 522 tests (every formation ever tested, the untested at p = 1).
Detected on 532 bars of 82179; 457 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 616 trades, E -0.066R, 90% CI [-0.134, +0.002], PF 0.86, total -40.7R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H4 | 141 | -1.0 | 0.983 | 0 | ok |
| NAS100@H4 | 101 | -5.0 | 0.899 | 1 | ok |
| EURUSD@H4 | 149 | -10.6 | 0.853 | 1 | ok |
| GBPUSD@H4 | 131 | -16.1 | 0.769 | 0 | ok |
| XTIUSD@H4 | 94 | -7.9 | 0.821 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 14 s._
