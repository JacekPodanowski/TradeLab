# tdi_cross_momentum · REJECTED

TDI green/red cross momentum (continuation). Claim: with the detected side, 1.0 ATR within 10 bars.
Tracks: EURUSD, XAUUSD, NAS100 × H4. Tested 2026-11-04, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.04 < 0.1; as a trade -0.06R after costs on 6546

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 4510 | 2035 | +0.014 | [-0.011, +0.039] | 0.3529 |
| high | 1427 | 950 | -0.015 | [-0.059, +0.028] | 0.5612 |
| low | 1821 | 1129 | +0.014 | [-0.024, +0.053] | 0.5453 |
| mid | 1262 | 949 | +0.047 | [+0.002, +0.093] | 0.0886 |
| long | 2246 | 1507 | +0.007 | [-0.029, +0.044] | 0.7410 |
| short | 2264 | 1488 | +0.021 | [-0.015, +0.057] | 0.3439 |
| 1st half | 2255 | 1028 | +0.016 | [-0.018, +0.051] | 0.4329 |
| 2nd half | 2255 | 1007 | +0.012 | [-0.024, +0.048] | 0.5927 |
| EURUSD@H4 | 1520 | 1329 | +0.015 | [-0.025, +0.056] | 0.5328 |
| NAS100@H4 | 1501 | 1314 | +0.006 | [-0.035, +0.047] | 0.8116 |
| XAUUSD@H4 | 1489 | 1269 | +0.021 | [-0.021, +0.062] | 0.4103 |

Target before stop: 50% of events vs 49% baseline (excess +0.008, 90% CI [-0.005, +0.020]).
FDR: p 0.3529, BH q 0.7492 over 639 tests (every formation ever tested, the untested at p = 1).
Detected on 7077 bars of 51487; 4510 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 6546 trades, E -0.061R, 90% CI [-0.081, -0.041], PF 0.88, total -399.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| EURUSD@H4 | 2220 | -105.0 | 0.908 | 3 | ok |
| XAUUSD@H4 | 2149 | -124.7 | 0.887 | 1 | ok |
| NAS100@H4 | 2177 | -170.1 | 0.85 | 4 | ok |

_Run time 17 s._
