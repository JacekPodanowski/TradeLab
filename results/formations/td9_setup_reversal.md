# td9_setup_reversal · REJECTED

TD Sequential 9-setup reversal (reversal). Claim: with the detected side, 1.0 ATR within 12 bars.
Tracks: XAUUSD, NAS100 × H1, H4. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.00 R, 90% CI top +0.03 < 0.1; as a trade -0.09R after costs on 3964

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 3725 | 2099 | +0.003 | [-0.023, +0.029] | 0.8621 |
| high | 1333 | 933 | -0.033 | [-0.077, +0.011] | 0.2211 |
| low | 1373 | 1002 | +0.027 | [-0.015, +0.070] | 0.2927 |
| mid | 1019 | 842 | +0.017 | [-0.034, +0.068] | 0.5894 |
| long | 1543 | 1182 | -0.007 | [-0.049, +0.036] | 0.8006 |
| short | 2182 | 1550 | +0.009 | [-0.025, +0.044] | 0.6534 |
| 1st half | 1862 | 1062 | -0.003 | [-0.040, +0.035] | 0.9045 |
| 2nd half | 1863 | 1037 | +0.008 | [-0.028, +0.045] | 0.7094 |
| NAS100@H1 | 1541 | 1348 | -0.046 | [-0.086, -0.006] | 0.0592 |
| NAS100@H4 | 342 | 342 | +0.122 | [+0.033, +0.211] | 0.0245 |
| XAUUSD@H1 | 1489 | 1331 | +0.017 | [-0.025, +0.060] | 0.5018 |
| XAUUSD@H4 | 353 | 353 | +0.039 | [-0.048, +0.126] | 0.4624 |

Target before stop: 48% of events vs 48% baseline (excess +0.000, 90% CI [-0.013, +0.013]).
FDR: p 0.8621, BH q 1.0000 over 164 tests (every formation ever tested, the untested at p = 1).
Detected on 3808 bars of 164942; 3725 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 3964 trades, E -0.090R, 90% CI [-0.115, -0.064], PF 0.83, total -355.0R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 1532 | -143.0 | 0.822 | 3 | ok |
| XAUUSD@H4 | 427 | -0.7 | 0.997 | 2 | ok |
| NAS100@H1 | 1587 | -220.4 | 0.742 | 6 | ok |
| NAS100@H4 | 418 | +9.1 | 1.046 | 2 | ok |

_Run time 81 s._
