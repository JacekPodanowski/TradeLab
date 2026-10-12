# three_soldiers_crows · REJECTED

Three white soldiers / three black crows (reversal). Claim: with the detected side, 1.0 ATR within 6 bars.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD × H1, H4. Tested 2026-10-12, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.03 R, 90% CI top +0.07 < 0.1; as a trade -0.07R after costs on 1583

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1538 | 1116 | +0.030 | [-0.009, +0.068] | 0.2014 |
| high | 616 | 491 | -0.003 | [-0.064, +0.058] | 0.9332 |
| low | 468 | 411 | +0.058 | [-0.013, +0.128] | 0.1770 |
| mid | 454 | 397 | +0.046 | [-0.024, +0.116] | 0.2762 |
| long | 914 | 747 | +0.018 | [-0.033, +0.069] | 0.5548 |
| short | 624 | 526 | +0.047 | [-0.017, +0.111] | 0.2243 |
| 1st half | 769 | 579 | +0.027 | [-0.028, +0.082] | 0.4210 |
| 2nd half | 769 | 537 | +0.033 | [-0.021, +0.087] | 0.3167 |
| BTCUSD@H1 | 101 | 101 | +0.101 | [-0.059, +0.262] | 0.2966 |
| BTCUSD@H4 | 21 | 21 | +0.090 | [-0.318, +0.498] | 0.7081 |
| EURUSD@H1 | 194 | 190 | +0.005 | [-0.100, +0.110] | 0.9426 |
| EURUSD@H4 | 51 | 51 | +0.074 | [-0.151, +0.299] | 0.5827 |
| GBPUSD@H1 | 217 | 212 | +0.069 | [-0.032, +0.170] | 0.2631 |
| GBPUSD@H4 | 45 | 45 | +0.028 | [-0.208, +0.265] | 0.8409 |
| NAS100@H1 | 217 | 212 | +0.131 | [+0.030, +0.231] | 0.0324 |
| NAS100@H4 | 51 | 51 | -0.232 | [-0.440, -0.023] | 0.0688 |
| USDJPY@H1 | 173 | 170 | +0.023 | [-0.096, +0.142] | 0.7518 |
| USDJPY@H4 | 51 | 51 | -0.187 | [-0.413, +0.040] | 0.1736 |
| XAUUSD@H1 | 162 | 160 | +0.036 | [-0.082, +0.154] | 0.6098 |
| XAUUSD@H4 | 45 | 45 | -0.147 | [-0.396, +0.102] | 0.3271 |
| XTIUSD@H1 | 169 | 164 | +0.044 | [-0.076, +0.165] | 0.5451 |
| XTIUSD@H4 | 41 | 41 | -0.115 | [-0.376, +0.145] | 0.4609 |

Target before stop: 43% of events vs 41% baseline (excess +0.019, 90% CI [-0.001, +0.040]).
FDR: p 0.2014, BH q 0.5322 over 256 tests (every formation ever tested, the untested at p = 1).
Detected on 1543 bars of 563500; 1538 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 1583 trades, E -0.067R, 90% CI [-0.108, -0.025], PF 0.86, total -105.7R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 162 | -5.3 | 0.927 | 0 | ok |
| XAUUSD@H4 | 52 | -8.1 | 0.717 | 0 | ok |
| NAS100@H1 | 217 | +0.2 | 1.003 | 1 | ok |
| NAS100@H4 | 59 | -14.0 | 0.577 | 1 | ok |
| EURUSD@H1 | 195 | -2.0 | 0.977 | 0 | ok |
| EURUSD@H4 | 57 | -0.7 | 0.974 | 1 | ok |
| GBPUSD@H1 | 216 | -10.0 | 0.898 | 2 | ok |
| GBPUSD@H4 | 52 | -7.7 | 0.721 | 0 | ok |
| USDJPY@H1 | 173 | -13.2 | 0.844 | 0 | ok |
| USDJPY@H4 | 59 | -7.7 | 0.762 | 0 | ok |
| BTCUSD@H1 | 101 | -3.6 | 0.921 | 1 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H4 | 23 | -1.9 | 0.848 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| XTIUSD@H1 | 171 | -20.8 | 0.761 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H4 | 46 | -10.8 | 0.597 | 1 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 51 s._
