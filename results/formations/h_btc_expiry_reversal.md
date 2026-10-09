# h_btc_expiry_reversal · REJECTED

BTC Deribit expiry-hour reversal (reversal). Claim: with the detected side, 1.0 ATR within 18 bars.
Tracks: BTCUSD × M5. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.04 < 0.1; as a trade -0.55R after costs on 2524

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2556 | 2281 | +0.012 | [-0.019, +0.043] | 0.5274 |
| high | 974 | 881 | +0.005 | [-0.046, +0.056] | 0.8807 |
| low | 864 | 765 | +0.017 | [-0.036, +0.070] | 0.5922 |
| mid | 718 | 663 | +0.015 | [-0.044, +0.075] | 0.6697 |
| long | 1260 | 1260 | -0.013 | [-0.059, +0.034] | 0.6489 |
| short | 1296 | 1296 | +0.036 | [-0.010, +0.082] | 0.1928 |
| 1st half | 1278 | 1138 | -0.015 | [-0.059, +0.029] | 0.5808 |
| 2nd half | 1278 | 1144 | +0.039 | [-0.005, +0.083] | 0.1491 |
| BTCUSD@M5 | 2556 | 2281 | +0.012 | [-0.019, +0.043] | 0.5274 |

Target before stop: 50% of events vs 50% baseline (excess +0.006, 90% CI [-0.009, +0.022]).
FDR: p 0.5274, BH q 0.8229 over 159 tests (every formation ever tested, the untested at p = 1).
Detected on 4554 bars of 710265; 2556 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 2524 trades, E -0.554R, 90% CI [-0.581, -0.527], PF 0.24, total -1397.9R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| BTCUSD@M5 | 2524 | -1397.9 | 0.244 | 589 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |

_Run time 12 s._
