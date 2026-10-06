# fx_weekend_gap_fill · REJECTED

FX and gold weekend gap fills early in the week (reversal). Claim: with the detected side, 0.3 ATR within 1d, in 60% of cases.
Tracks: EURUSD, GBPUSD, USDJPY, XAUUSD × M5. Tested 2026-10-06, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.02 R, 90% CI top +0.06 < 0.1; as a trade -0.00R after costs on 321

**Claim warning:** random bars reach the 0.3-ATR target first 61% of the time (> 60%): a wider target makes it a real claim.

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.3 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 321 | 205 | +0.019 | [-0.025, +0.063] | 0.4776 |
| high | 106 | 76 | -0.077 | [-0.164, +0.010] | 0.1446 |
| low | 133 | 105 | +0.070 | [+0.006, +0.135] | 0.0714 |
| mid | 82 | 73 | +0.060 | [-0.011, +0.131] | 0.1656 |
| long | 212 | 158 | +0.041 | [-0.009, +0.092] | 0.1792 |
| short | 109 | 88 | -0.024 | [-0.101, +0.052] | 0.5986 |
| 1st half | 160 | 107 | -0.033 | [-0.101, +0.036] | 0.4300 |
| 2nd half | 161 | 98 | +0.071 | [+0.015, +0.126] | 0.0371 |
| EURUSD@M5 | 90 | 90 | +0.039 | [-0.033, +0.112] | 0.3707 |
| GBPUSD@M5 | 114 | 114 | -0.019 | [-0.093, +0.054] | 0.6608 |
| USDJPY@M5 | 117 | 117 | +0.041 | [-0.024, +0.106] | 0.2997 |

Target before stop: 66% of events vs 61% baseline (excess +0.045, 90% CI [-0.002, +0.091]); claimed 60%.
FDR: p 0.4776, BH q 0.8222 over 105 tests (every formation ever tested, the untested at p = 1).
Detected on 321 bars of 3212685; 321 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 0.3 ATR, closed at the horizon), after costs: 321 trades, E -0.003R, 90% CI [-0.048, +0.041], PF 0.98, total -1.1R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| EURUSD@M5 | 90 | +2.1 | 1.144 | 0 | ok |
| GBPUSD@M5 | 114 | -4.3 | 0.825 | 0 | ok |
| USDJPY@M5 | 117 | +1.1 | 1.058 | 0 | ok |
| XAUUSD@M5 | 0 | +0.0 | - | 0 | ok |

_Run time 710 s._
