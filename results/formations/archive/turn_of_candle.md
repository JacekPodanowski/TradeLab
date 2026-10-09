# turn_of_candle · REJECTED

Turn-of-the-candle drift (timing). Claim: with the detected side, 0.1 ATR within 1 bars.
Tracks: BTCUSD, ETHUSD × M1. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.04 R, 90% CI top -0.03 < 0.1; as a trade -0.67R after costs on 355071

**Claim warning:** random bars reach the 0.1-ATR target first 70% of the time (> 60%): a wider target makes it a real claim.

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.1 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 407933 | 2289 | -0.035 | [-0.037, -0.033] | 0.0000 |
| high | 149758 | 2211 | -0.034 | [-0.037, -0.031] | 0.0000 |
| low | 138951 | 2008 | -0.039 | [-0.042, -0.036] | 0.0000 |
| mid | 119224 | 2226 | -0.032 | [-0.035, -0.029] | 0.0000 |
| long | 407933 | 2289 | -0.035 | [-0.037, -0.033] | 0.0000 |
| 1st half | 203966 | 1200 | -0.050 | [-0.052, -0.047] | 0.0000 |
| 2nd half | 203967 | 1090 | -0.021 | [-0.024, -0.018] | 0.0000 |
| BTCUSD@M1 | 210427 | 2289 | -0.036 | [-0.039, -0.034] | 0.0000 |
| ETHUSD@M1 | 197506 | 2218 | -0.034 | [-0.036, -0.032] | 0.0000 |

Target before stop: 69% of events vs 70% baseline (excess -0.016, 90% CI [-0.018, -0.013]).
FDR: p 0.0000, BH q - over 206 tests (every formation ever tested, the untested at p = 1).
Detected on 407943 bars of 6837504; 407933 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 0.1 ATR, closed at the horizon), after costs: 355071 trades, E -0.669R, 90% CI [-0.677, -0.661], PF 0.00, total -237479.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| BTCUSD@M1 | 183361 | -117925.4 | 0.001 | 27123 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| ETHUSD@M1 | 171710 | -119553.9 | - | 25846 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |

_Run time 239 s._
